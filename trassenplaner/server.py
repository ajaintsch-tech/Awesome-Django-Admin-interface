#!/usr/bin/env python3
"""Startet den DB InfraGO Trassenplaner lokal (nur Python-Standardbibliothek).

Aufruf:
    python3 trassenplaner/server.py                  # http://127.0.0.1:8000/
    python3 trassenplaner/server.py --port 9000
    python3 trassenplaner/server.py --host 0.0.0.0   # im LAN erreichbar, z. B. für Handy/Tablet
    python3 trassenplaner/server.py --open           # Browser automatisch öffnen

Unter Windows (PowerShell 5) entsprechend: py trassenplaner\\server.py
"""
import argparse
import functools
import http.server
import os
import sys
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    # Feste MIME-Typen: Unter Windows liest Python sie sonst aus der Registry,
    # dort ist .js gelegentlich falsch als text/plain eingetragen.
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".html": "text/html; charset=utf-8",
        ".js": "text/javascript; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".svg": "image/svg+xml",
    }

    def end_headers(self) -> None:
        # Preview-App: immer die aktuelle Datei ausliefern.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main() -> int:
    parser = argparse.ArgumentParser(description="Trassenplaner Preview-Server")
    parser.add_argument("--host", default="127.0.0.1",
                        help="Adresse (Standard 127.0.0.1; 0.0.0.0 für Zugriff aus dem LAN)")
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8000")))
    parser.add_argument("--open", action="store_true", help="Browser nach dem Start öffnen")
    args = parser.parse_args()

    handler = functools.partial(Handler, directory=HERE)
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    try:
        httpd = http.server.ThreadingHTTPServer((args.host, args.port), handler)
    except OSError as exc:
        print(f"Port {args.port} auf {args.host} ist nicht verfügbar ({exc}). "
              f"Anderen Port wählen, z. B. --port {args.port + 1}", file=sys.stderr)
        return 1

    shown = "127.0.0.1" if args.host in ("0.0.0.0", "") else args.host
    url = f"http://{shown}:{args.port}/"
    print(f"Trassenplaner läuft auf {url} (Strg+C beendet)", flush=True)
    if args.open:
        webbrowser.open(url)
    with httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nBeendet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
