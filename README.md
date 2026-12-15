# Enterprise AI Inference Platform Engineering Blueprint

Experimental companion to the Medium article. Not production-ready.

![Architecture](docs/architecture/platform.svg)

## Contents
- [Architecture diagrams](docs/architecture/): SVG and Mermaid.
- [Architectural decisions](docs/adr/).
- [Kubernetes lab](kubernetes/README.md).
- [Policy examples](policies/README.md).
- [Benchmarks](benchmarks/README.md).
- [Threat model](docs/threat-model.md).

## Scope
Private-by-default vLLM lab; Kinference evaluation only. The policy evaluator is not wired into the runtime. No cloud fallback is enabled. The lab is not an authenticated enterprise gateway. Never expose it publicly or use confidential data.

## References
- https://docs.vllm.ai/
- https://kubernetes.io/docs/
- https://www.openpolicyagent.org/docs/
- https://llm-d.ai/

## Local checks
Run `python -m unittest discover -s tests` and `opa test policies/opa`. GPU and router integration require a separate test environment.

## License
Apache-2.0; model weights and external dependencies retain their own licenses.

## Review status
See [foundation review](docs/foundation-review.md). The diagrams describe a target architecture, not implemented controls.

## Functional candidate
See [integration guide](docs/functional-inference.md). Helm chart, native worker/pool examples, mock tests and manual blocking scan are included. Actual GPU, gateway and release tuple validation remain mandatory.

See [independent functional review](docs/functional-review.md) and [internal exposure ADR](docs/adr/016.md).
