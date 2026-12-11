from http.server import SimpleHTTPRequestHandler, HTTPServer
from http import HTTPStatus
from urllib.parse import urlsplit
from .endpoint import Endpoint, EndpointMethod

endpoints: list[Endpoint] = []

class ServerHandler(SimpleHTTPRequestHandler):
  def _send(self, status: HTTPStatus, payload: bytes, content_type="text/html; charset=utf-8"):
    self.send_response(status)
    self.send_header("Content-Type", content_type)
    self.send_header("Content-Length", str(len(payload)))
    self.end_headers()
    self.wfile.write(payload)

  def do_GET(self):
    path = urlsplit(self.path).path
    for endpoint in endpoints:
      if endpoint.method != EndpointMethod.GET: continue
      args = endpoint.match(path)
      if args is None: continue
      try:
        result = endpoint.callback(*args)
      except Exception:
        self._send(HTTPStatus.INTERNAL_SERVER_ERROR, b"<h1>500 Internal Server Error</h1>")
        raise
      body = result if isinstance(result, bytes) else str(result if result is not None else "").encode("utf-8")
      self._send(HTTPStatus.OK, body)
      return
    self._send(HTTPStatus.NOT_FOUND, b"<h1>404 Not Found</h1>")

def add_get(route: str, callback):
  endpoints.append(Endpoint(route, EndpointMethod.GET, callback))

def GET(route: str):
  def decorator(func):
    add_get(route, func)
    return func
  return decorator

def start_server(host: str = "0.0.0.0", port: int = 8080):
  HTTPServer((host, port), ServerHandler).serve_forever()
