# Import Flask to handle HTTP requests
from flask import Flask, request

# Create a Flask app
app = Flask(__name__)

# Define a route (endpoint)
@app.route("/", methods=["GET"])
def hello_world():
    # Return a simple response
    return "Hello, Cloud Run!"

# Another route wit
