from src.endpoint import Endpoint

def test_endpoint_extract_route_without_params():
  endpoint = "/home/about/<name:str>"
  result = Endpoint.extract_route_without_params(endpoint)
  assert result == "/home/about"

def test_endpoint_match_static():
  from src.endpoint import EndpointMethod
  e = Endpoint("/home", EndpointMethod.GET, lambda: "x")
  assert e.match("/home") == []
  assert e.match("/other") is None

def test_endpoint_match_params():
  from src.endpoint import EndpointMethod
  e = Endpoint("/user/<id:num>", EndpointMethod.GET, lambda id: id)
  assert e.match("/user/5") == [5]
  assert e.match("/user/abc") is None
  assert e.match("/user") is None
