#!/usr/bin/env bash
set -euo pipefail
image=${1:?image required}
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --entrypoint python "$image" -c 'import os,vllm,torch,triton,ssl; assert os.getuid()==10001; assert vllm.__version__.startswith("0.32.0"); print(vllm.__version__,torch.version.cuda,ssl.OPENSSL_VERSION)'
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --entrypoint python "$image" -m vllm.entrypoints.openai.api_server --help >/dev/null
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --entrypoint bash "$image" -ec 'test "$(id -u)" = 10001; test -w "$HOME"; dpkg-query -W linux-libc-dev; command -v cc; printf "#include <stdint.h>\nint main(void){return 0;}\n" >/tmp/smoke.c; cc /tmp/smoke.c -o /tmp/smoke; /tmp/smoke'

# Exercise the actual image entrypoint, not only an overridden command.
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges "$image" --help >/dev/null
