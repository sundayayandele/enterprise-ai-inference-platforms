FROM docker.io/vllm/vllm-openai@sha256:6ee133356d49ed24cee03dd0cda3d3980279a11c107ce3e752c89e76540f41c9
USER root
ARG DEBIAN_FRONTEND=noninteractive
# Preserve compiler and kernel headers: Triton/native extensions may compile at runtime.
# Upgrade installed OS packages without installing recommended packages.
RUN apt-get update && apt-get upgrade -y --no-install-recommends && apt-get clean && rm -rf /var/lib/apt/lists/*
# Apply known Python fixes using the interpreter that serves vLLM; fail on incompatible metadata.
COPY containers/vllm/requirements-security.txt /tmp/requirements-security.txt
RUN python -m pip install --no-cache-dir --upgrade -r /tmp/requirements-security.txt && python -m pip check && rm /tmp/requirements-security.txt
# Validate imports at build time without loading model weights.
RUN python -c "import vllm, torch, triton; assert vllm.__version__.startswith('0.32.0')"
