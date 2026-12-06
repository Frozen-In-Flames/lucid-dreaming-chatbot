"""Tests for Claim 6: the program runs fully offline. No network call,
no account, no storage: a normal session creates no file.
"""

import io
import os
import socket
import tempfile
import unittest

from lucid_dreaming.chatbot import run_chat
from lucid_dreaming.demo import transcript_lines


class TestNoNetwork(unittest.TestCase):
    def test_source_has_no_network_imports(self):
        package = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
        banned = ("import socket", "import requests", "urllib",
                  "http.client", "socket.create_connection")
        for root, _, files in os.walk(os.path.join(package, "lucid_dreaming")):
            for name in files:
                if not name.endswith(".py"):
                    continue
                path = os.path.join(root, name)
                with open(path, encoding="utf-8") as handle:
                    source = handle.read()
                for token in banned:
                    self.assertNotIn(
                        token, source, f"{token} found in {path}"
                    )

    def test_session_runs_with_sockets_disabled(self):
        real_socket = socket.socket

        def blocked(*args, **kwargs):
            raise AssertionError("network call attempted")

        socket.socket = blocked
        try:
            transcript_lines()
            stream_in = io.StringIO(
                "What is lucid dreaming?\n"
                "Give me a dream scenario\n"
                "quit\n"
            )
            stream_out = io.StringIO()
            code = run_chat(stream_in, stream_out, name="Alex", seed=1)
            self.assertEqual(code, 0)
            self.assertIn("Goodbye, sweet dreams.", stream_out.getvalue())
        finally:
            socket.socket = real_socket

    def test_no_file_created_during_normal_session(self):
        with tempfile.TemporaryDirectory() as tmp:
            before = set(os.listdir(tmp))
            stream_in = io.StringIO(
                "What is lucid dreaming?\n"
                "Tell me a story\n"
                "Give me a dream scenario\n"
                "quit\n"
            )
            stream_out = io.StringIO()
            old_cwd = os.getcwd()
            try:
                os.chdir(tmp)
                code = run_chat(stream_in, stream_out, name="Alex", seed=1)
            finally:
                os.chdir(old_cwd)
            self.assertEqual(code, 0)
            self.assertEqual(set(os.listdir(tmp)), before)


if __name__ == "__main__":
    unittest.main()
