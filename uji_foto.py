"""Jalankan galeri dan uji satu foto di Mac tanpa menulis ke folder eksperimen."""

import base64
import json
import math
import mimetypes
import re
import sys
import webbrowser
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from threading import Lock
from time import perf_counter
from urllib.parse import parse_qs, urlsplit
from urllib.request import urlopen

import numpy as np
from PIL import Image

from src.engine import Engine, METHODS, ROOT, read, square

HOST, PORT = "127.0.0.1", 8765
URL = f"http://{HOST}:{PORT}"
MAX_BYTES = 25 * 1024 * 1024
BUSY = Lock()
# Halaman boleh dibuka di server ini, Live Server VS Code atau langsung dari Finder.
ORIGINS = {"null"} | {f"http://{host}:{port}" for host in (HOST, "localhost")
                      for port in (PORT, 5500)}


def png(array):
    stream = BytesIO()
    Image.fromarray(array).save(stream, "PNG", compress_level=2)
    return stream.getvalue()


def decode(raw):
    stream = BytesIO(raw)
    try:
        with Image.open(stream, formats=("JPEG", "PNG", "WEBP", "HEIF")) as image:
            if image.width * image.height > 52_000_000:
                raise ValueError()
        stream.seek(0)
        return read(stream)
    except (OSError, SyntaxError, ValueError, EOFError, Image.DecompressionBombError) as exc:
        raise ValueError("Gunakan foto JPG, PNG, WebP atau HEIC yang valid, maksimal 52 MP.") from exc


def settings(query):
    params = parse_qs(query)
    try:
        percent, radius, x, y = [int(params[key][0]) for key in ("percent", "radius", "x", "y")]
    except (KeyError, ValueError) as exc:
        raise ValueError("Lengkapi pengaturan mask dan radius.") from exc
    if percent not in (10, 25, 40) or not 1 <= radius <= 9:
        raise ValueError("Ukuran mask atau radius tidak sesuai.")
    mask = square(percent)
    side = int(np.count_nonzero(mask[256]))
    if not (0 <= x <= 512 - side and 0 <= y <= 512 - side):
        raise ValueError("Kotak mask melewati batas foto.")
    offset = (512 - side) // 2
    return np.roll(mask, (y - offset, x - offset), axis=(0, 1)), radius


@lru_cache(maxsize=1)
def models():
    from src.quality import load_model
    if not (ROOT / "models/torch/hub/checkpoints/squeezenet1_1-b8a52dc0.pth").is_file():
        raise FileNotFoundError("Bobot LPIPS belum tersedia")
    return Engine(), load_model()


def compare(ref, mask, radius):
    from src.quality import scores
    engine, quality = models()
    damaged = ref.copy()
    damaged[mask > 0] = 0
    results = []
    for name in METHODS:
        start = perf_counter()
        image = engine.predict(name, damaged, mask, radius=radius)
        seconds = perf_counter() - start
        metrics = scores(quality, ref, image, mask)
        values = {key: float(value) if math.isfinite(value) else None
                  for key, value in metrics.items() if key.endswith("_mask")}
        results.append(dict(method=name, seconds=seconds, **values,
                            png=base64.b64encode(png(image)).decode("ascii")))
    return results


def public_files():
    """Sajikan hanya halaman laporan dan berkas yang ditautkan di dalamnya."""
    files = {}
    for name in ("laporan", "results"):
        page = ROOT / name / "index.html"
        if not page.is_file():
            continue
        files[f"/{name}/index.html"] = page
        for link in re.findall(r'(?:href|src)="([^"]+)"', page.read_text(encoding="utf-8")):
            path = (page.parent / urlsplit(link).path).resolve()
            if path.suffix not in {".jpg", ".png", ".pdf", ".csv"}:
                continue
            if any(path.is_relative_to(ROOT / folder) for folder in ("laporan", "results")):
                files["/" + path.relative_to(ROOT).as_posix()] = path
    return files


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, body=b"", mime="application/json"):
        if not isinstance(body, bytes):
            body = json.dumps(body, allow_nan=False).encode()
        self.send_response(status)
        origin = self.headers.get("Origin")
        if origin in ORIGINS and self.path.startswith("/api/"):
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Access-Control-Allow-Methods", "POST, GET, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, X-CPMK4")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)

    def allowed(self):
        return (self.headers.get("Host") in {f"{HOST}:{PORT}", f"localhost:{PORT}"}
                and self.headers.get("Origin", URL) in ORIGINS)

    def do_OPTIONS(self):
        self.reply(204 if self.allowed() else 403)

    def do_GET(self):
        if not self.allowed():
            return self.reply(403)
        path = urlsplit(self.path).path
        if path == "/api/status":
            return self.reply(200, {"app": "cpmk4"})
        if path == "/":
            self.send_response(302)
            self.send_header("Location", "/laporan/index.html#coba")
            self.end_headers()
            return
        file = self.server.files.get(path)
        if file is None or not file.is_file():
            return self.reply(404)
        self.reply(200, file.read_bytes(), mimetypes.guess_type(str(file))[0] or "application/octet-stream")

    def do_POST(self):
        if not self.allowed() or self.headers.get("X-CPMK4") != "1":
            return self.reply(403)
        url = urlsplit(self.path)
        if url.path not in ("/api/prepare", "/api/compare"):
            return self.reply(404)
        length = self.headers.get("Content-Length", "")
        if not length.isdigit() or len(length) > 9 or not 0 < int(length) <= MAX_BYTES:
            return self.reply(413, {"error": "Batas ukuran foto 25 MB."})
        if not BUSY.acquire(blocking=False):
            return self.reply(409, {"error": "Masih memproses foto lain. Coba lagi sebentar."})
        try:
            self.connection.settimeout(30)
            image = decode(self.rfile.read(int(length)))
            if url.path == "/api/prepare":
                return self.reply(200, png(image), "image/png")
            mask, radius = settings(url.query)
            self.reply(200, compare(image, mask, radius))
        except ValueError as exc:
            self.reply(400, {"error": str(exc)})
        except (BrokenPipeError, ConnectionResetError, TimeoutError):
            pass
        except Exception as exc:
            print("Gagal memproses foto:", type(exc).__name__, file=sys.stderr)
            self.reply(500, {"error": "Periksa model dan dependensi. Jalankan bash setup.sh dari folder proyek."})
        finally:
            BUSY.release()


def main():
    gallery = URL + "/laporan/index.html#coba"
    try:
        server = ThreadingHTTPServer((HOST, PORT), Handler)
    except OSError as exc:
        try:
            with urlopen(URL + "/api/status", timeout=2) as response:
                if json.load(response).get("app") != "cpmk4":
                    raise exc
        except (OSError, ValueError, AttributeError):
            sys.exit(f"Port {PORT} sedang digunakan. Tutup aplikasi yang memakai port itu lalu coba lagi.")
        if "--tanpa-browser" not in sys.argv:
            webbrowser.open(gallery)
        return
    server.files = public_files()
    print(f"Buka {gallery}\nBiarkan jendela ini terbuka. Tekan Ctrl+C untuk berhenti.", flush=True)
    if "--tanpa-browser" not in sys.argv:
        webbrowser.open(gallery)
    with server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
