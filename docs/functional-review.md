# Independent PR #3 review
PR #3 already merged at 7ff5fc490f08eb390ffec3cb88f949c51fa7266e. Original 12 files reviewed; original CI succeeded. Corrective branch created from main.
- README and guide: clarify candidate status.
- Chart metadata, values, templates: candidate image digest selected from Docker Hub published layer page; registry pull and scan must establish validity. Router examples match published guide but tagged CRD schema validation remains open.
- Install script and route: independently released Gateway chart versions unresolved. Do not install on production. Internal service admission guard prevents unsafe service types, not proof of working internal gateway.
- Workflows: pin action SHAs retrieved from upstream commits; add blocking candidate image scan and CycloneDX generation; add kind API server test and admission denial test. Branch protection and retained SBOM artifact not configured.
- Benchmark and mock test: existing nonstreaming mock tested; streaming needs dedicated mock tests.
Sources: https://kinference.buoyant.io/docs/getting-started/ ; https://kinference.buoyant.io/docs/guides/basic-inference-serving/ ; https://github.com/BuoyantIO/gateway ; https://hub.docker.com/layers/vllm/vllm-openai/v0.28.0/images/sha256-2a7cde230b59f3ce6cab33dd245ba6bee41aa87b38c9fe84f966ff24016813ce
Remaining CPU gates: exact gateway chart versions/digests, all control-plane images scan, native CRD server validation, actual gateway routing and auth using mock worker, CNI enforcement test, artifact retention, mandatory branch protection. GPU gates: actual vLLM load, CUDA/driver compatibility, KV event/replay, cache routing, streaming throughput, failure and saturation. No production readiness claim.
