import http.server
from pathlib import Path
import subprocess
import sys
import threading
import unittest


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        status = {"/project?active=1": 200, "/elsewhere": 302}.get(self.path, 404)
        self.send_response(status)
        if status == 302:
            self.send_header("Location", "/project?active=1")
        self.end_headers()
        self.wfile.write(b"example-project")

    def log_message(self, *_args):
        pass


class SmokeTest(unittest.TestCase):
    def test_expected_route_content_and_failure(self):
        with http.server.HTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            self.addCleanup(thread.join)
            self.addCleanup(server.shutdown)
            root = f"http://127.0.0.1:{server.server_port}"
            for route, marker, expected in (
                ("/project?active=1", "example-project", 0),
                ("/project?active=1", "other-project", 1),
                ("/missing", "example-project", 1),
                ("/elsewhere", "example-project", 1),
            ):
                with self.subTest(route=route, marker=marker):
                    result = subprocess.run(
                        [
                            sys.executable,
                            str(Path(__file__).with_name("check.py")),
                            root + route,
                            "--contains",
                            marker,
                        ],
                        capture_output=True,
                        timeout=10,
                    )
                    self.assertEqual(result.returncode, expected, result.stdout)
