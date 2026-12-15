FROM docker.io/vllm/vllm-openai@sha256:6ee133356d49ed24cee03dd0cda3d3980279a11c107ce3e752c89e76540f41c9
USER root
ARG DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get upgrade -y --no-install-recommends && apt-get clean && rm -rf /var/lib/apt/lists/*
COPY containers/vllm/requirements-security.txt /tmp/requirements-security.txt
COPY containers/vllm/resolve-python.sh /tmp/resolve-python.sh
RUN bash /tmp/resolve-python.sh && rm /tmp/resolve-python.sh /tmp/requirements-security.txt
RUN groupadd -g 10001 inference && useradd -u 10001 -g 10001 -m -d /home/inference inference && mkdir -p /home/inference/.cache && chown -R 10001:10001 /home/inference
ENV HOME=/home/inference XDG_CACHE_HOME=/home/inference/.cache HF_HOME=/home/inference/.cache/huggingface TRITON_CACHE_DIR=/home/inference/.cache/triton
ENV PATH=/opt/runtime-python:$PATH
WORKDIR /home/inference
USER 10001:10001
RUN python -c "import vllm, torch, triton; assert vllm.__version__ == '0.32.0'"

ENTRYPOINT ["/opt/runtime-python/python", "-m", "vllm.entrypoints.openai.api_server"]
