"""Bounded, opt-in text and image requests for a local Ollama backend."""
from base64 import b64encode
from dataclasses import dataclass
from http.client import HTTPConnection, HTTPException
import json
import math
import re


class InferenceError(RuntimeError):
    """A transport or response failure without model payload in the message."""


@dataclass(frozen=True)
class ModelRequest:
    request_id: str
    model: str
    text: str
    image: bytes | None = None

    def __post_init__(self):
        if not isinstance(self.request_id, str) or not re.fullmatch(r"[a-zA-Z0-9._-]{1,128}", self.request_id):
            raise ValueError("use a non-sensitive request identifier")
        if not isinstance(self.model, str) or not re.fullmatch(r"[a-zA-Z0-9_.-]+(?::[a-zA-Z0-9_.-]+)?", self.model):
            raise ValueError("only simple local model identifiers are supported")
        if "cloud" in self.model.lower():
            raise ValueError("cloud models are outside the contract")
        if not isinstance(self.text, str) or not self.text.strip() or len(self.text.encode()) > 65536:
            raise ValueError("text is required and limited to 64 KiB")
        if self.image is not None and (not isinstance(self.image, bytes)
                or len(self.image) > 1024 * 1024
                or not self.image.startswith((b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff"))):
            raise ValueError("image must be JPEG or PNG bytes, at most 1 MiB")


@dataclass(frozen=True)
class ModelResponse:
    request_id: str
    model: str
    text: str
    finish_reason: str | None


class LocalOllama:
    def __init__(self, *, port=11434, timeout=30.0):
        if type(port) is not int or not 1 <= port <= 65535:
            raise ValueError("invalid loopback port")
        if type(timeout) not in (int, float) or not 0 < timeout <= 120 or not math.isfinite(timeout):
            raise ValueError("timeout must be in (0, 120] seconds")
        self._port, self._timeout = port, timeout

    def infer(self, request: ModelRequest, *, synthetic_only: bool) -> ModelResponse:
        if synthetic_only is not True:
            raise ValueError("only synthetic inputs to an isolated local backend are in scope")
        message = {"role": "user", "content": request.text}
        if request.image is not None:
            message["images"] = [b64encode(request.image).decode("ascii")]
        body = json.dumps({"model": request.model, "messages": [message], "stream": False})
        connection = HTTPConnection("127.0.0.1", self._port, timeout=self._timeout)
        try:
            connection.request("POST", "/api/chat", body, {"Content-Type": "application/json"})
            response = connection.getresponse()
            if response.status != 200:
                raise InferenceError(f"local backend HTTP status {response.status}")
            raw = response.read(1024 * 1024 + 1)
            if len(raw) > 1024 * 1024:
                raise InferenceError("local backend response exceeds 1 MiB")
        except TimeoutError:
            raise InferenceError("local backend timed out") from None
        except (OSError, HTTPException):
            raise InferenceError("local backend transport failed") from None
        finally:
            connection.close()
        try:
            data = json.loads(raw)
            msg, reason = data["message"], data.get("done_reason")
            if (data["done"] is not True or data["model"] != request.model
                    or msg["role"] != "assistant" or not isinstance(msg["content"], str)
                    or (reason is not None and not isinstance(reason, str))):
                raise ValueError("unexpected response fields")
        except (TypeError, KeyError, ValueError, UnicodeError):
            raise InferenceError("local backend response does not match the contract") from None
        return ModelResponse(request.request_id, data["model"], msg["content"], reason)


__all__ = ["InferenceError", "LocalOllama", "ModelRequest", "ModelResponse"]
