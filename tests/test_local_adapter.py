import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lib_vlm import InferenceError, LocalOllama, ModelRequest


class LocalAdapterTests(unittest.TestCase):
    @patch("lib_vlm.HTTPConnection")
    def test_synthetic_image_roundtrip(self, wire):
        reply = wire.return_value.getresponse.return_value
        reply.status = 200
        reply.read.return_value = b'{"model":"demo:latest","done":true,"message":{"role":"assistant","content":"square"}}'
        image = b"\x89PNG\r\n\x1a\n"
        value = LocalOllama().infer(ModelRequest("case1", "demo:latest", "Name a shape", image), synthetic_only=True)
        self.assertEqual(value.text, "square")
        self.assertEqual(value.request_id, "case1")
        wire.assert_called_once_with("127.0.0.1", 11434, timeout=30.0)
        method, path, body, _ = wire.return_value.request.call_args.args
        self.assertEqual((method, path), ("POST", "/api/chat"))
        payload = json.loads(body)
        self.assertIs(payload["stream"], False)
        self.assertEqual(payload["messages"][0]["images"], ["iVBORw0KGgo="])
        wire.return_value.close.assert_called_once()

    @patch("lib_vlm.HTTPConnection")
    def test_unclassified_input_and_cloud_model_denied(self, wire):
        with self.assertRaises(ValueError):
            LocalOllama().infer(ModelRequest("a", "demo", "text"), synthetic_only=False)
        with self.assertRaises(ValueError):
            ModelRequest("a", "demo:cloud", "text")
        wire.assert_not_called()

    @patch("lib_vlm.HTTPConnection")
    def test_redirect_is_not_followed(self, wire):
        reply = wire.return_value.getresponse.return_value
        reply.status = 302
        with self.assertRaisesRegex(InferenceError, "302"):
            LocalOllama().infer(ModelRequest("a", "demo", "text"), synthetic_only=True)
        wire.return_value.request.assert_called_once()
        wire.return_value.close.assert_called_once()

    @patch("lib_vlm.HTTPConnection")
    def test_malformed_provider_data_not_exposed(self, wire):
        reply = wire.return_value.getresponse.return_value
        reply.status = 200
        for invalid in (b"secret", b"{}", b"x" * (1024 * 1024 + 1)):
            reply.read.return_value = invalid
            with self.assertRaises(InferenceError) as failure:
                LocalOllama().infer(ModelRequest("a", "demo", "text"), synthetic_only=True)
            self.assertNotIn("secret", str(failure.exception))
