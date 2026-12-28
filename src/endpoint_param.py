from __future__ import annotations
from enum import auto, StrEnum
import re

class InvalidEndpointParamType(Exception): pass
class InvalidEndpointParamName(Exception): pass
class InvalidEndpointParamTypeName(Exception): pass

class EndpointParamType(StrEnum):
  String = "str"
  Number = "num"

  @staticmethod
  def str_to_param(name) -> EndpointParamType:
    match name:
      case EndpointParamType.String.value: return EndpointParamType.String
      case EndpointParamType.Number.value: return EndpointParamType.Number
      case _: raise InvalidEndpointParamTypeName(f"{name} is not a valid param type")

class EndpointParam:
  param_name: str
  param_type: EndpointParamType

  def __init__(self, name: str, type: EndpointParamType):
    if name == "" or name is None: raise InvalidEndpointParamName()
    self.param_name = name

    if not isinstance(type, EndpointParamType):
      raise InvalidEndpointParamType()

    self.param_type = type

  @staticmethod
  def extract_endpoint_params(route: str) -> list[EndpointParam]:
    """Extract endpoint parameters using format: <name:type>"""
    params = []

    for param in re.finditer(r"<([a-z]*):([a-z]*)>", route):
      name = param.group(1).strip()
      type = param.group(2).strip()
      params.append(EndpointParam(name, EndpointParamType.str_to_param(type)))

    return params
    
  @staticmethod
  def extract_param_name(param: str) -> str:
    return re.search(r"<([a-z]*):[a-z]*>", param).group(1)
