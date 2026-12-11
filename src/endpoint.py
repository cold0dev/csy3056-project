from enum import Enum, auto

class EndpointParamType(Enum):
  String = auto()
  Number = auto()

class EndpointParam:
  param_name: str
  param_type: EndpointParamType

class Endpoint:
  route: str
  params: list[EndpointParam]