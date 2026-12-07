"""Serve the Jeopardy builder locally and open it in the browser.

Usage: python serve.py [folder_with_media] [port]
YouTube embeds only play over http(s), not file://, so always launch via this script.
Files in folder_with_media (images/audio/video) are served next to the page, so a
clue can reference them with a relative path such as "photo.png".
"""
import http.server, os, shutil, socketserver, sys, tempfile, threading, webbrowser

here = os.path.dirname(os.path.abspath(__file__))
page = os.path.join(here, "..", "assets", "jeopardy-builder-bonus.html")
media = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None
port = int(sys.argv[2]) if len(sys.argv) > 2 else 8000

root = tempfile.mkdtemp(prefix="jeopardy_")
if media and os.path.isdir(media):
    shutil.copytree(media, root, dirs_exist_ok=True)
shutil.copy(page, root)
os.chdir(root)

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")  # YouTube embeds
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()

socketserver.TCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("localhost", port), Handler) as srv:
    url = f"http://localhost:{port}/jeopardy-builder-bonus.html"
    print(f"Serving on {url}  (Ctrl+C to stop)")
    threading.Timer(1, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        shutil.rmtree(root, ignore_errors=True)
