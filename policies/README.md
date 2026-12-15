# Policy examples
The JSON contract and Rego evaluator are illustrative, not Kinference CRDs. A trusted gateway must authenticate the caller, derive tenant/classification, call OPA, enforce the result, and prevent direct model access. Default deny. No runtime integration yet.

The trusted enforcement point must derive pool_tenant from server-side routing metadata, never client input. The evaluator is unit-tested only; quotas, classification, residency and identity verification require separate enforcement. JSON is descriptive and is not automatically loaded by OPA.
