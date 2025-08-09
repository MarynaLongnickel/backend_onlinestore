from flask import Flask
import json
from .about import me

app = Flask("__name__") # Instance of Flask class

# Create end points
@app.get("/") # localhost:8000/
def home():
    return f"Hello world from Flask server"

@app.get("/test/")
def test():
    return f"test"

@app.get("/api/version")
def version():
    return json.dumps("1.0")

@app.get("/api/about")
def about():
    return json.dumps(me)