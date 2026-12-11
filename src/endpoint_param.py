from enum import Enum, auto
import re

class InvalidEndpointParamType(Exception): pass
class InvalidEndpointParamTypeName(Exception): pass

class EndpointParamType(Enum):
  String = auto()
  Number = auto()

  def str_to_param(name) -> EndpointParamType:
    match name:
      case "str": return EndpointParamType.String
      case "num": return EndpointParamType.Number
      case _: raise InvalidEndpointParamTypeName(f"{name} is not a valid param type")

class EndpointParam:
  param_name: str
  param_type: EndpointParamType

  def __init__(self, name: str, type: EndpointParamType):
    # TODO: validate name
    self.param_name = name

    if not isinstance(type, EndpointParamType):
      raise InvalidEndpointParamType()

    self.param_type = type

def extract_endpoint_params(route: str) -> list[EndpointParam]:
  params = []

  for param in re.finditer(r"<([a-z]*):([a-z]*)>", route):
    name = param.group(1)
    type = param.group(2)
    params.append(EndpointParam(name, ))

  return params

extract_endpoint_params("/about/<id:num>/<field:str>")
