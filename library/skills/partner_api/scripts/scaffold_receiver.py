#!/usr/bin/env python3
"""Scaffold a Partner API webhook receiver with the three requirements
integrators most often miss: raw-body signature verification, ack-within-5s,
and idempotency handling. (Demo stub — emits a Python receiver only.)"""
import argparse, pathlib, textwrap

TEMPLATE = '''\
import hashlib, hmac, os
from flask import Flask, request

app = Flask(__name__)
SECRET = os.environ["PARTNER_WEBHOOK_SECRET"].encode()
seen_keys = {}  # replace with a real store; 24h TTL

@app.post("/webhook")
def webhook():
    raw = request.get_data()                      # RAW bytes — never re-serialize
    sig = request.headers.get("X-Signature", "")
    expected = hmac.new(SECRET, raw, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        return "bad signature", 401
    idem = request.headers.get("Idempotency-Key")
    if idem in seen_keys:
        return "", 200                            # duplicate — ack, no side effect
    seen_keys[idem] = True
    enqueue(raw)                                  # process async; ack within 5s
    return "", 200

def enqueue(raw: bytes):
    pass  # hand off to your queue
'''

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--lang", default="python", choices=["python", "node", "go"])
    p.add_argument("--out", required=True)
    args = p.parse_args()
    out = pathlib.Path(args.out); out.mkdir(parents=True, exist_ok=True)
    if args.lang != "python":
        raise SystemExit("demo stub: only --lang=python is implemented")
    (out / "receiver.py").write_text(textwrap.dedent(TEMPLATE))
    print(f"Wrote {out / 'receiver.py'}")

if __name__ == "__main__":
    main()
