# Kinference compatibility gate (2026-12-15)
Upstream release documentation identifies v0.1.0-alpha.8. The tagged README states that rate limiting, semantic classification and multiple replicas are not implemented. It describes a gRPC control plane consuming vLLM cache events and engine metrics, paired with a proxy such as Buoyant Gateway. Do not treat it as an authentication or HA boundary.
- https://github.com/Kinference-AI/kinference/tree/v0.1.0-alpha.8
- https://kinference.buoyant.io/docs/getting-started/
- https://kinference.buoyant.io/docs/guides/basic-inference-serving/
- https://docs.vllm.ai/en/latest/deployment/k8s/
Documentary compatibility: Kubernetes and vLLM are intended upstream integrations. Exact release tuple (Kubernetes, Gateway API, gateway, Kinference, vLLM, CUDA/driver, model) is not runtime validated. Pin all artifacts and record hashes. Confirm worker model aliases, metrics and KV-event configuration with the upstream guide; verify installed CRD schemas and gateway routing before applying native resources. No speculative CRDs in this foundation. Test denial and no external fallback during controller outage, then compare against direct vLLM and llm-d. Do not use restricted data.
