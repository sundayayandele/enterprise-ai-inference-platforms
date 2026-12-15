"""Single streaming synthetic request; client-side approximate TPOT."""
import argparse
import json
import os
import time
import urllib.request
from benchmarks.load import validate_url, NoRedirect

def measure(url, model):
    validate_url(url)
    headers = {"Content-Type":"application/json"}
    if os.getenv("INFERENCE_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["INFERENCE_API_KEY"]
    body = json.dumps({"model":model,"messages":[{"role":"user","content":"Explain caching briefly."}],"stream":True,"stream_options":{"include_usage":True},"max_tokens":64,"temperature":0}).encode()
    opener = urllib.request.build_opener(NoRedirect(),urllib.request.ProxyHandler({}))
    start = time.monotonic()
    first = last = tokens = None
    done = False
    with opener.open(urllib.request.Request(url,data=body,headers=headers),timeout=120) as response:
        for line in response:
            if not line.startswith(b"data:"):
                continue
            raw = line[5:].strip()
            if raw == b"[DONE]":
                done = True
                break
            event = json.loads(raw)
            if event.get("usage"):
                tokens = event["usage"]["completion_tokens"]
            for choice in event.get("choices",[]):
                if choice.get("delta",{}).get("content"):
                    last = time.monotonic()
                    if first is None:
                        first = last
    if not done or first is None or type(tokens) is not int or tokens < 1:
        raise ValueError("incomplete stream or usage")
    return {"ttft_seconds":first-start,"approx_tpot_seconds":(last-first)/(tokens-1) if tokens>1 else None,"completion_tokens":tokens,"end_to_end_seconds":time.monotonic()-start}

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--url",required=True)
    p.add_argument("--model",required=True)
    a=p.parse_args()
    print(json.dumps(measure(a.url,a.model),indent=2))
