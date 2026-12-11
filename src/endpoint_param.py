from enum import Enum, auto

class InvalidEndpointParamType(Exception): pass

class EndpointParamType(Enum):
  String = auto()
  Number = auto()

class EndpointParam:
  param_name: str
  param_type: EndpointParamType

  def __init__(self, name: str, type: EndpointParamType):
    # TODO: validate name
    self.param_name = name

    if not isinstance(type, EndpointParamType):
      raise InvalidEndpointParamType()

    self.param_type = type