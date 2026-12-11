import sys, os
sys.path.append(os.getcwd())

from src.server import GET, start_server

@GET("/home")
def home():
  return "<h1>Hello World</h1>"

@GET("/about/<name:str>")
def about(name):
  return f"<h1>About {name}</h1>"

if __name__ == "__main__":
  start_server()
