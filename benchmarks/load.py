import argparse
import concurrent.futures
import json
import math
import os
import time
import urllib.request

def percentile(values, p):
    if not values:
        return None
    return sorted(values)[max(0, math.ceil(len(values)*p)-1)]

def request(url, model):
    body = json.dumps({"model":model,"messages":[{"role":"user","content":"Explain caching in two sentences."}],"max_tokens":64,"temperature":0}).encode()
    headers = {"Content-Type":"application/json"}
    if os.getenv("INFERENCE_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["INFERENCE_API_KEY"]
    start = time.monotonic()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=headers), timeout=120) as response:
            result = json.load(response)
        return time.monotonic()-start, result.get("usage",{}).get("completion_tokens",0), True
    except Exception:
        return time.monotonic()-start, 0, False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--requests", type=int, default=20)
    parser.add_argument("--concurrency", type=int, default=2)
    a = parser.parse_args()
    if min(a.requests,a.concurrency)<1:
        parser.error("positive requests and concurrency required")
    start = time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.concurrency) as pool:
        rows = list(pool.map(lambda _: request(a.url,a.model), range(a.requests)))
    elapsed = time.monotonic()-start
    good = [r for r in rows if r[2]]
    latency = [r[0] for r in good]
    print(json.dumps({"requests":len(rows),"errors":len(rows)-len(good),"p50_seconds":percentile(latency,.5),"p95_seconds":percentile(latency,.95),"output_tokens_per_second":sum(r[1] for r in good)/elapsed},indent=2))
    raise SystemExit(1 if len(good)!=len(rows) else 0)

if __name__ == "__main__":
    main()
