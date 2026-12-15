#!/usr/bin/env bash
set -euo pipefail
# Stop before mutating a cluster when the release inventory is incomplete.
python3 scripts/release_gate.py --complete >/dev/null
# This installer is not an approved deployment path until chart/image binding
# and native Gateway integration are verified.
echo 'Gateway deployment blocked pending verified chart-to-image binding and internal-only integration' >&2
exit 1
: "${GATEWAY_CHART_VERSION:?Set verified gateway chart version}"
: "${GATEWAY_CRDS_VERSION:?Set verified gateway CRD chart version}"
: "${LAB_CONTEXT:?Set isolated Kubernetes context}"
test "$(kubectl config current-context)" = "$LAB_CONTEXT"
kubectl apply --server-side -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.5.1/standard-install.yaml
helm upgrade --install gateway-crds oci://ghcr.io/buoyantio/charts/gateway-crds --version "$GATEWAY_CRDS_VERSION" -n kinference-system --create-namespace
helm upgrade --install gateway oci://ghcr.io/buoyantio/charts/gateway --version "$GATEWAY_CHART_VERSION" -n kinference-system --wait --timeout 5m
helm upgrade --install kinference-crds oci://cr.kinference.ai/kinference-ai/charts/kinference-crds --version 0.1.0-alpha.8 -n kinference-system
helm upgrade --install kinference oci://cr.kinference.ai/kinference-ai/charts/kinference --version 0.1.0-alpha.8 --set extension.enabled=true -n kinference-system --wait --timeout 5m
kubectl api-resources --api-group=kinference.buoyant.io
