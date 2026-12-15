#!/usr/bin/env bash
set -euo pipefail
image=${1:?image required}
docker run --rm --network none --entrypoint python "$image" -m pip check
docker run --rm --network none --entrypoint python "$image" -c 'import vllm, torch, triton, ssl; assert vllm.__version__.startswith("0.32.0"); print(vllm.__version__, torch.__version__, torch.version.cuda, ssl.OPENSSL_VERSION)'
docker run --rm --network none --entrypoint python "$image" -m vllm.entrypoints.openai.api_server --help >/dev/null
# Retain and examine development dependencies; never purge automatically.
docker run --rm --network none --entrypoint bash "$image" -ec 'dpkg-query -W linux-libc-dev; apt-cache rdepends --installed linux-libc-dev; command -v cc; printf "#include <stdint.h>\nint main(void){return 0;}\n" >/tmp/smoke.c; cc /tmp/smoke.c -o /tmp/smoke; /tmp/smoke'
