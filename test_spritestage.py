import re
import threading
import unittest
import urllib.request
import xml.etree.ElementTree as ET
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).parent
INDEX = ROOT / "index.html"
DEMO_SVG = ROOT / "assets" / "demo.svg"


class SpriteStageTests(unittest.TestCase):
    def test_index_html_is_offline_zero_cdn_and_complete(self) -> None:
        html_txt = INDEX.read_text(encoding="utf-8")
        self.assertIn("spritestage", html_txt)
        self.assertIn("makePixelSheet", html_txt)
        self.assertIn("Onion Skin", html_txt)
        self.assertIn("Copy CSS @keyframes", html_txt)
        self.assertIn("Copy JSON Atlas", html_txt)
        # Ensure zero external CDN script/stylesheet links
        self.assertIsNone(re.search(r'<script[^>]+src="https?://', html_txt, re.I))
        self.assertIsNone(re.search(r'<link[^>]+href="https?://', html_txt, re.I))

    def test_local_http_serve_returns_200(self) -> None:
        class QuietHandler(SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=str(ROOT), **kwargs)

            def log_message(self, format: str, *args: object) -> None:
                return

        srv = ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
        port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/index.html", timeout=5) as r:
                self.assertEqual(r.status, 200)
                body = r.read().decode("utf-8")
                self.assertIn("<canvas id=\"stage\"", body)
        finally:
            srv.shutdown()
            srv.server_close()

    def test_demo_svg_is_valid_animated_xml(self) -> None:
        svg_txt = DEMO_SVG.read_text(encoding="utf-8")
        ET.fromstring(svg_txt)
        self.assertIn("@keyframes", svg_txt)


if __name__ == "__main__":
    unittest.main()
