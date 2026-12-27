import json
import os
from urllib.request import Request, ProxyHandler, build_opener

LOCAL = build_opener(ProxyHandler({}))
ANSWER_SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": ["string", "null"]},
        "evidence": {
            "type": "array",
            "maxItems": 2,
            "items": {
                "type": "object",
                "properties": {"id": {"type": "integer"}, "quote": {"type": "string"}},
                "required": ["id", "quote"],
                "additionalProperties": False,
            },
        },
    },
    "required": ["answer", "evidence"],
    "additionalProperties": False,
}


def request(port, route, payload):
    headers = {"Content-Type": "application/json"}
    key = os.getenv("LLAMA_API_KEY")
    if key:
        headers["Authorization"] = f"Bearer {key}"
    req = Request(
        f"http://127.0.0.1:{port}{route}", json.dumps(payload).encode(),
        headers,
    )
    with LOCAL.open(req, timeout=180) as response:
        return json.load(response)


def complete(messages):
    result = request(8091, "/v1/chat/completions", {
        "messages": messages, "temperature": 0, "seed": 42, "max_tokens": 250,
        "response_format": {"type": "json_object", "schema": ANSWER_SCHEMA},
        "chat_template_kwargs": {"enable_thinking": False},
    })
    return result["choices"][0]["message"]["content"]


def embed(texts):
    response = request(8092, "/v1/embeddings", {"input": texts})
    return [row["embedding"] for row in sorted(response["data"], key=lambda row: row["index"])]
