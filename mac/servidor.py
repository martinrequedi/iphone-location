#!/usr/bin/env python3
"""Servidor en el Mac: la app del iPhone le pide poner/quitar la ubicación falsa."""
import json, subprocess
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UDID = "00008150-00022CCC220A401C"
PUERTO = 8765


def devicectl(*args):
    p = subprocess.run(["/usr/bin/xcrun", "devicectl", "device", "simulate", "location", *args,
                        "--device", UDID], capture_output=True, text=True, timeout=60)
    return p.returncode == 0, (p.stdout + p.stderr).strip()[-400:]


class H(BaseHTTPRequestHandler):
    def _resp(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        self._resp(200, {"ok": True, "servidor": "ubicacion"})

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        try:
            d = json.loads(self.rfile.read(n) or b"{}")
        except Exception:
            d = {}
        if self.path == "/poner":
            try:
                lat, lon = float(d["lat"]), float(d["lon"])
            except Exception:
                return self._resp(400, {"ok": False, "msg": "faltan lat/lon"})
            ok, msg = devicectl("coordinate", f"--latitude={lat:.7f}", f"--longitude={lon:.7f}")
        elif self.path == "/quitar":
            ok, msg = devicectl("clear")
        else:
            return self._resp(404, {"ok": False, "msg": "ruta desconocida"})
        self._resp(200 if ok else 500, {"ok": ok, "msg": msg})


ThreadingHTTPServer(("0.0.0.0", PUERTO), H).serve_forever()
