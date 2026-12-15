import unittest
from pathlib import Path

class RuntimeEntrypointTests(unittest.TestCase):
    def test_explicit_entrypoint(self):
        d = Path("containers/vllm/Dockerfile").read_text()
        self.assertIn('ENTRYPOINT ["/opt/runtime-python/python", "-m", "vllm.entrypoints.openai.api_server"]', d)
        self.assertIn("USER 10001:10001", d)
    def test_entrypoint_smoke(self):
        s = Path("containers/vllm/smoke.sh").read_text()
        self.assertIn('"$image" --help', s)
    def test_evidence_after_smoke_failure(self):
        w = Path(".github/workflows/hardened-runtime.yml").read_text()
        self.assertIn("if: always() && !cancelled()", w)
        self.assertIn("--severity HIGH,CRITICAL --exit-code 1", w)
