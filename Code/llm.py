"""
llm.py

Small Gemini client using only the Python standard library.

Put this in a file called .env in the project folder:
    GEMINI_API_KEY=your key here
    LLM_MODEL=gemini-3.5-flash-lite

We use Gemini 3.5 Flash-Lite because on the free tier it allows 15 requests a
minute and 500 a day, which is plenty for the app and the evaluation.

Quick test:
    python Code/llm.py
"""

import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DEFAULT_MODEL = "gemini-3.5-flash-lite"
MIN_GAP = 4.5          # seconds between calls, keeps us under 15 requests a minute
_last_call = [0.0]


class LLMError(RuntimeError):
    pass


def load_env():
    """Read KEY=value lines from .env (project folder first, then its parent)."""
    for path in (HERE / ".env", HERE.parent / ".env"):
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                line = line.split("#", 1)[0].strip()
                if "=" in line:
                    key, value = line.split("=", 1)
                    value = value.strip().strip('"').strip("'")
                    if value:                       # skip empty lines like GEMINI_API_KEY=
                        os.environ.setdefault(key.strip(), value)


load_env()


def api_key():
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        raise LLMError("No API key found. Add GEMINI_API_KEY=... to the .env file in the project folder.")
    return key


def model_name():
    return os.environ.get("LLM_MODEL") or DEFAULT_MODEL


def generate(prompt, system="", max_tokens=2048):
    """Send one prompt to Gemini and return the text of the answer."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name()}:generateContent"
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"maxOutputTokens": max_tokens}}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    data = json.dumps(body).encode("utf-8")

    last_error = "unknown error"
    for attempt in range(4):
        wait = MIN_GAP - (time.time() - _last_call[0])
        if wait > 0:
            time.sleep(wait)
        _last_call[0] = time.time()
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json",
                                                              "x-goog-api-key": api_key()})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                reply = json.loads(r.read().decode("utf-8"))
            parts = reply.get("candidates", [{}])[0].get("content", {}).get("parts", [])
            text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
            if not text.strip():
                raise LLMError("Empty answer from the model: " + json.dumps(reply)[:300])
            return text.strip()
        except urllib.error.HTTPError as e:
            last_error = f"HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:300]}"
            if e.code in (429, 500, 503):        # rate limit or busy server: wait and try again
                time.sleep(10 * (attempt + 1))
                continue
            raise LLMError(last_error)
        except (urllib.error.URLError, TimeoutError) as e:
            last_error = f"network error: {e}"
            time.sleep(3)
    raise LLMError(last_error)


if __name__ == "__main__":
    print("Model:", model_name())
    print(generate("Reply with just the word OK."))
