#!/usr/bin/env bash
set -euo pipefail
# Identify interpreter that owns vLLM; never modify unrelated system Python.
py=""
for candidate in /opt/venv/bin/python /opt/venv/bin/python3 /opt/vllm/.venv/bin/python /opt/vllm/venv/bin/python /usr/local/bin/python3 /usr/bin/python3; do
  if [[ -x "$candidate" ]] && "$candidate" -c 'import importlib.metadata as m; assert m.version("vllm").startswith("0.32.0")' 2>/dev/null; then
    py="$candidate"
    break
  fi
done
test -n "$py"
echo "Selected vLLM interpreter: $py"
# PEP 668: retain upstream native packages through system-site-packages,
# but install security updates in an isolated virtual environment.
if "$py" -c 'import sys; sys.exit(0 if sys.prefix == sys.base_prefix else 1)'; then
  "$py" -m venv --system-site-packages /opt/inference-venv
  py=/opt/inference-venv/bin/python
fi
# Avoid PEP 668 overrides. Use existing pip or uv explicitly against this interpreter.
mkdir -p /opt/runtime-python /opt/runtime-evidence
printf '#!/bin/sh\nexec "%s" "$@"\n' "$py" > /opt/runtime-python/python
chmod 0755 /opt/runtime-python/python
# A wrapper preserves the original interpreter location and virtualenv discovery.
/opt/runtime-python/python -c 'import importlib.metadata as m; assert m.version("vllm") == "0.32.0"'
if "$py" -m pip --version >/dev/null 2>&1; then
  "$py" -m pip install --no-cache-dir --upgrade -r /tmp/requirements-security.txt
  "$py" -m pip check
  "$py" -c 'import importlib.metadata as m; assert m.version("vllm") == "0.32.0"'
elif command -v uv >/dev/null; then
  uv pip install --python "$py" --no-cache -r /tmp/requirements-security.txt
  uv pip check --python "$py"
else
  echo "No supported package manager in upstream environment" >&2
  exit 1
fi
"$py" -c 'import importlib.metadata as m,json; print(json.dumps(sorted((d.metadata["Name"],d.version) for d in m.distributions()),indent=2))' > /opt/runtime-evidence/python-inventory.json
dpkg-query -W -f='${Package}\t${Version}\n' | sort > /opt/runtime-evidence/os-inventory.tsv
