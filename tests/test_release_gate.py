import unittest
import json
from pathlib import Path
from scripts.release_gate import validate

class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        self.lock=json.loads(Path("release/runtime-lock.json").read_text())
        self.candidate=Path("release/vllm-candidate.txt").read_text().strip()
    def test_candidate(self):
        self.assertEqual(len(validate(self.lock,self.candidate)),4)
    def test_unresolved(self):
        with self.assertRaises(ValueError):
            validate(self.lock,self.candidate,True)
    def test_mutable(self):
        self.lock["images"][0]["image"]="vllm:latest"
        with self.assertRaises(ValueError):
            validate(self.lock,self.candidate)
    def test_drift(self):
        with self.assertRaises(ValueError):
            validate(self.lock,"different")
