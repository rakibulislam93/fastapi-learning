from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}


# @app.get("/") is a decorator expression.
# app is our FastAPI application object.
# get() is a method used to define a GET endpoint.
# "/" is the URL path of this endpoint.
# root() is the function that runs when a request comes to this endpoint.
# The function returns a JSON response.