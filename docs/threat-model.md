# Threat model
Assets: prompts, model artifacts, credentials, tenant metadata and GPU capacity.

Trust boundaries: client/gateway, gateway/policy engine, router/model workers, external provider and telemetry.

Threats and controls: forged identity (verified JWT), unauthorized egress (default-deny network), cross-tenant leakage (dedicated workers), exhaustion (quotas), artifact tampering (digest verification), prompt logging (minimize telemetry). Residual risks include prompt injection, model output errors, privileged operator compromise and CNI bypass. All controls require independent verification; lab does not implement full gateway.
