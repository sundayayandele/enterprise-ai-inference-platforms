import argparse
import json
import re
from pathlib import Path

DIGEST = re.compile(r"^[a-zA-Z0-9._:/-]+@sha256:[a-f0-9]{64}$")
EXPECTED = {"vllm", "kinference", "gateway-cp", "gatewayd"}

def validate(lock, candidate, complete=False):
    rows = lock["images"]
    names = [r["name"] for r in rows]
    if set(names) != EXPECTED or len(names) != len(EXPECTED):
        raise ValueError("runtime inventory mismatch")
    if lock["platform"] != "linux/amd64":
        raise ValueError("unsupported platform")
    for row in rows:
        image = row["image"]
        if image is None:
            if complete:
                raise ValueError("unresolved image: " + row["name"])
            continue
        if not DIGEST.fullmatch(image):
            raise ValueError("mutable image: " + row["name"])
    if next(r["image"] for r in rows if r["name"] == "vllm") != candidate:
        raise ValueError("candidate drift")
    if complete and any(not v for v in lock["charts"].values()):
        raise ValueError("unresolved chart versions")
    return rows

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--complete", action="store_true")
    args = parser.parse_args()
    lock = json.loads(Path("release/runtime-lock.json").read_text())
    rows = validate(lock, Path("release/vllm-candidate.txt").read_text().strip(), args.complete)
    rejected = {row["image"] for row in json.loads(Path("release/rejected-images.json").read_text())}
    if any(row["image"] in rejected for row in rows):
        raise ValueError("rejected image present in runtime inventory")
    for row in rows:
        if row["image"]:
            print(row["name"], row["image"])

if __name__ == "__main__":
    main()
