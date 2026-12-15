#!/usr/bin/env bash
set -euo pipefail
kubectl create namespace inference-lab
kubectl apply --server-side -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.5.1/standard-install.yaml
helm template lab charts/inference-lab -n inference-lab > /tmp/lab.yaml
kubectl -n inference-lab apply --dry-run=server --validate=strict -f /tmp/lab.yaml
kubectl -n inference-lab apply -f /tmp/lab.yaml
test "$(kubectl -n inference-lab get deploy inference-worker -o jsonpath='{.spec.replicas}')" = 0
test "$(kubectl -n inference-lab get svc inference-worker -o jsonpath='{.spec.type}')" = ClusterIP
kubectl -n inference-lab get networkpolicy inference-worker
kubectl -n inference-lab delete -f /tmp/lab.yaml
kubectl apply -f kubernetes/kinference/internal-gateway-guard.yaml
kubectl wait --for=jsonpath='{.status.observedGeneration}'=1 validatingadmissionpolicy/inference-lab-internal-services --timeout=60s || true
# Wait for admission binding propagation; require a rejection before success.
denied=0
for i in $(seq 1 30); do
  if ! kubectl -n inference-lab create service loadbalancer forbidden --tcp=80:80 --dry-run=server -o yaml >/tmp/guard.out 2>/tmp/guard.err; then
    grep -q 'Only internal ClusterIP' /tmp/guard.err
    denied=1
    break
  fi
  sleep 2
done
test "$denied" = 1
kubectl -n inference-lab create service clusterip allowed --tcp=80:80 --dry-run=server
