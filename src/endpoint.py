from enum import Enum, auto
from .endpoint_param import EndpointParam, EndpointParamType

class InvalidEndpointMethod(Exception): pass
class EmptyCallbackException(Exception): pass
class EndpointPathAfterParamException(Exception): pass

class EndpointMethod(Enum):
  GET = auto()
  POST = auto()
  PUT = auto()
  DELETE = auto()

class Endpoint:
  route: str
  method: EndpointMethod
  params: list[EndpointParam]

  # urllib.parse.urlsplit
  @staticmethod
  def extract_route_without_params(route: str) -> str:
    path = []
    parts = route.split("/")
    param_start = False

    for part in parts:
      if "<" not in part:
        if param_start: raise EndpointPathAfterParamException()
        path.append(part)
      else:
        param_start = True

    return "/".join(path)

  def __init__(self, route: str, method: EndpointMethod, callback):
    if not isinstance(method, EndpointMethod):
      raise InvalidEndpointMethod()

    # TODO: make validation more specific
    if callback is None: raise EmptyCallbackException()

    self.route = Endpoint.extract_route_without_params(route)
    self.method = method
    self.callback = callback

    if "<" in route:
      self.params = EndpointParam.extract_endpoint_params(route)
    else:
      self.params = []

  def match(self, path: str):
    """Return the converted param values if path matches this endpoint, else None."""
    if not self.params:
      return [] if path == self.route else None

    if not path.startswith(self.route + "/"):
      return None
    values = path[len(self.route) + 1:].split("/")
    if len(values) != len(self.params):
      return None

    result = []
    for value, param in zip(values, self.params):
      if value == "": return None
      if param.param_type == EndpointParamType.Number:
        try: result.append(float(value) if "." in value else int(value))
        except ValueError: return None
      else:
        result.append(value)
    return result
