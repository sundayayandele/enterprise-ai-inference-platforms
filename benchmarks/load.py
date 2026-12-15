import argparse
import concurrent.futures
import json
import math
import os
import time
import urllib.request
from urllib.parse import urlsplit

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def validate_url(url):
    p = urlsplit(url)
    if p.username or p.password or p.fragment or not p.hostname:
        raise ValueError("invalid endpoint")
    if p.scheme != "https" and not (p.scheme == "http" and p.hostname in {"localhost", "127.0.0.1", "::1"}):
        raise ValueError("HTTPS required except loopback")

def percentile(values, p):
    if not values:
        return None
    return sorted(values)[max(0, math.ceil(len(values)*p)-1)]

def parse_response(result):
    if not result.get("choices"):
        raise ValueError("missing choices")
    n = result["usage"]["completion_tokens"]
    if type(n) is not int or n < 0:
        raise ValueError("invalid token count")
    return n

def request(url, model, prompt, max_tokens):
    validate_url(url)
    body = json.dumps({"model":model,"messages":[{"role":"user","content":prompt}],"max_tokens":max_tokens,"temperature":0,"stream":False}).encode()
    headers = {"Content-Type":"application/json"}
    if os.getenv("INFERENCE_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["INFERENCE_API_KEY"]
    start = time.monotonic()
    try:
        opener = urllib.request.build_opener(NoRedirect(), urllib.request.ProxyHandler({}))
        with opener.open(urllib.request.Request(url, data=body, headers=headers), timeout=120) as response:
            result = json.load(response)
        return time.monotonic()-start, parse_response(result), True
    except Exception:
        return time.monotonic()-start, 0, False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--requests", type=int, default=20)
    parser.add_argument("--concurrency", type=int, default=2)
    parser.add_argument("--warmup", type=int, default=2)
    parser.add_argument("--max-tokens", type=int, default=64)
    parser.add_argument("--workload", choices=["shared-prefix","unique"], default="unique")
    a = parser.parse_args()
    if min(a.requests,a.concurrency,a.max_tokens)<1 or a.warmup<0:
        parser.error("positive requests, concurrency and max tokens required; warmup nonnegative")
    try:
        validate_url(a.url)
    except ValueError as exc:
        parser.error(str(exc))
    def run(i):
        prompt = "Explain caching in two sentences."
        if a.workload == "unique":
            prompt = f"Synthetic case {i}: " + prompt
        return request(a.url,a.model,prompt,a.max_tokens)
    for i in range(a.warmup):
        if not run(-i-1)[2]:
            raise SystemExit("warmup failed")
    start = time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.concurrency) as pool:
        rows = list(pool.map(run, range(a.requests)))
    elapsed = time.monotonic()-start
    good = [r for r in rows if r[2]]
    latency = [r[0] for r in good]
    print(json.dumps({"model":a.model,"workload":a.workload,"concurrency":a.concurrency,"warmup":a.warmup,"max_tokens":a.max_tokens,"requests":len(rows),"errors":len(rows)-len(good),"elapsed_seconds":elapsed,"p50_seconds":percentile(latency,.5),"p95_seconds":percentile(latency,.95),"p99_seconds":percentile(latency,.99),"successful_requests_per_second":len(good)/elapsed,"output_tokens_per_second":sum(r[1] for r in good)/elapsed},indent=2))
    raise SystemExit(1 if len(good)!=len(rows) else 0)

if __name__ == "__main__":
    main()
