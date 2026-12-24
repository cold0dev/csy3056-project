from src.endpoint import Endpoint

def test_endpoint_extract_route_without_params():
  endpoint = "/home/about/<name:str>"
  result = Endpoint.extract_route_without_params(endpoint)
  assert result == "/home/about"
  
def test_endpoint_extract_route_with_params():
  endpoint = "/home/<name:str>/about"
  result = Endpoint.extract_route_with_params(endpoint)
  print(result)
  assert result == [('home', 'PATH'), ('name', 'PARAM'), ('about', 'PATH')]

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

def test_endpoint_match_mixed_route():
  from src.endpoint import EndpointMethod
  e = Endpoint("/user/<name:str>/items/<id:num>/details", EndpointMethod.GET, lambda name, id: (name, id))
  assert e.match("/user/sam/items/2.5/details") == ["sam", 2.5]
  assert e.match("/user/sam/posts/2/details") is None
  assert e.match("/user/sam/items/2/edit") is None
  assert e.match("/user//items/2/details") is None
  assert e.match("/user/sam/items/2/details/extra") is None

def test_endpoint_match_root():
  from src.endpoint import EndpointMethod
  e = Endpoint("/", EndpointMethod.GET, lambda: "x")
  assert e.match("/") == []
  assert e.match("/home") is None
