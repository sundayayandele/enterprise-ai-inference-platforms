# Isolated GPU lab
Prerequisites: authorized Kubernetes cluster with GPU device plugin and NetworkPolicy-enforcing CNI, approved local chat model and verified vLLM image digest. Base is intentionally scaled to zero. Do not deploy on shared production infrastructure.
1. Create namespace: `kubectl apply -f kubernetes/base/namespace.yaml`.
2. Stage verified model files in a PVC named model-data in inference-lab; provisioning and artifact verification are operator responsibilities.
3. Create secret vllm-lab-auth with key api-key from an approved secret manager. Do not commit credentials.
4. Replace IMAGE_DIGEST and MODEL_PATH in a local copy of base/deployment.yaml. Validate the selected image supports VLLM_API_KEY and the CLI flags.
5. Render with kubectl kustomize; run kubectl apply --dry-run=server -k kubernetes/base against the target cluster, then apply after approval.
6. Scale manually: kubectl -n inference-lab scale deploy/vllm --replicas=1. Wait for rollout. Port-forward to localhost only: kubectl -n inference-lab port-forward svc/vllm 8000:8000 --address 127.0.0.1. Set INFERENCE_API_KEY securely and run synthetic requests.
7. Verify missing/wrong API key returns an error on inference endpoints, authorized request succeeds, other pods cannot connect, and egress is blocked. Port-forward is a privileged Kubernetes API operation and may bypass NetworkPolicy; restrict RBAC. No public ingress.
8. Scale back to zero. Delete only lab-owned resources; deleting the namespace may delete model PVCs.
The API key is lab authentication, not tenant authorization. Probes and metrics may have different authentication behavior. GPU runtime, image non-root compatibility and CNI behavior remain unverified. No cloud fallback.
