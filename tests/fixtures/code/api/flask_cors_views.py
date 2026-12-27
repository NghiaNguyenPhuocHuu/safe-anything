import flask_cors
from flask import Flask
from flask_cors import cross_origin

app = Flask(__name__)


@app.get("/account")
@cross_origin(origins="*")
def account():
    return {"account": "example"}


@app.get("/orders")
@flask_cors.cross_origin(methods=["GET"], origins=["*"])
def orders():
    return {"orders": []}


# Safe: one fixed origin.
@app.get("/profile")
@cross_origin(origins="https://app.example.com")  # was @cross_origin(origins="*")
def profile():
    return {"profile": "example"}


# Safe: a function of the project's own with the same name, not the decorator in use.
def cross_origin(origins="*"):
    return origins


# Safe: the wildcards are commented out.
@app.get("/settings")
@flask_cors.cross_origin(
    methods=(  # GET) origins="*"
        "GET",
    ),
    # origins="*",
    origins=[
        "https://app.example.com",
        # "*",
    ],
)
def settings():
    return {"settings": {}}
