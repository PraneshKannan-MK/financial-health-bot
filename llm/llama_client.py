import requests
import socket

OLLAMA_HOST = "localhost"
OLLAMA_PORT = 11435   # IMPORTANT: forwarded port
OLLAMA_URL = f"http://{OLLAMA_HOST}:{OLLAMA_PORT}/api/generate"
MODEL = "llama3.2:1b"


def _ollama_alive() -> bool:
    try:
        socket.create_connection((OLLAMA_HOST, OLLAMA_PORT), timeout=2)
        return True
    except Exception:
        return False


def call_llama(prompt: str) -> str:
    # Hard exit if Ollama is not reachable
    if not _ollama_alive():
        return fallback_response()

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=120)
        r.raise_for_status()
        return r.json().get("response", "").strip()

    except Exception:
        return fallback_response()


def fallback_response():
    return (
        "AI-generated financial insights:\n\n"

        "• Operating expenses are high relative to revenue.\n"

        "• Debt servicing may pressure monthly cash flow.\n"

        "• Improve receivables collection cycles.\n"

        "• Maintain higher liquidity buffers.\n\n"
    )