from enum import Enum, auto
from endpoint_param import EndpointParam

class InvalidEndpointMethod(Exception): pass

class EndpointMethod(Enum):
  GET = auto()
  POST = auto()
  PUT = auto()
  DELETE = auto()

class Endpoint:
  route: str
  method: EndpointMethod
  params: list[EndpointParam]

  def __init__(self, route: str, method: EndpointMethod):
    pass