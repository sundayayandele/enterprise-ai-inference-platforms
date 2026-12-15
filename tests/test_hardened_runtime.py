import unittest
from pathlib import Path
class HardenedRuntimeTests(unittest.TestCase):
    def test_base_digest(self):
        dockerfile=Path("containers/vllm/Dockerfile").read_text()
        candidate=Path("release/vllm-candidate.txt").read_text().strip()
        self.assertEqual(dockerfile.splitlines()[0],"FROM "+candidate)
    def test_no_header_purge(self):
        self.assertNotIn("apt-get purge",Path("containers/vllm/Dockerfile").read_text())
    def test_blocking_scan(self):
        workflow=Path(".github/workflows/hardened-runtime.yml").read_text()
        self.assertIn("--severity HIGH,CRITICAL --exit-code 1",workflow)
        self.assertNotIn("ignore-unfixed",workflow)
