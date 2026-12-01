# First Look at FastAPI 🚀

In this chapter, we will create our first FastAPI application and understand how it works.

## 1. Create Your First Application

First, create a Python file named `main.py`.

Write the following code:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}
```

## 2. Understanding the Code

Let's understand each part.

### Import FastAPI

```python
from fastapi import FastAPI
```

We import the FastAPI class from the fastapi package.

### Create an Application

```python
app = FastAPI()
```

This creates a FastAPI application.

We use the `app` object to create API endpoints.

### Create an Endpoint

```python
@app.get("/")
```

- `@app.get("/")` is a decorator expression.
- `app` is our FastAPI application object.
- `get()` is a method used to create a GET endpoint.
- `/` is the URL path.

### Create a Function

```python
def root():
    return {"message": "Hello World"}
```

`root()` is a normal Python function.

When a GET request comes to `/`, FastAPI calls this function.

The function returns a Python dictionary.

FastAPI automatically converts this dictionary into a JSON response.

## 3. What is a GET Request?

GET is an HTTP method used to get data from a server.

For example, when we want to get user information, we can use a GET request.

In our example, `@app.get("/")` creates a GET endpoint.

## 4. Run Your Application

Open your terminal inside the project directory.

Run the following command:

```bash
fastapi dev main.py
```

Your application will start on:

```text
http://127.0.0.1:8000
```

Open this URL in your browser.

You should see:

```json
{
    "message": "Hello World"
}
```

## 5. API Documentation

FastAPI automatically creates API documentation.

You can access it using these URLs:

**Swagger UI:**

http://127.0.0.1:8000/docs

**ReDoc:**

http://127.0.0.1:8000/redoc

You can see and test your API endpoints using Swagger UI.

## 6. Practice Tasks

Try to create these endpoints yourself.

**Task 1:** Create a GET endpoint at `/welcome`.

Response:

```json
{
    "message": "Welcome to FastAPI"
}
```

**Task 2:** Create a GET endpoint at `/student`.

Response:

```json
{
    "name": "Rahim",
    "age": 20,
    "department": "CSE"
}
```

**Task 3:** Create a GET endpoint at `/about`.

Return a message about yourself.

---

## Summary

In this chapter, we learned:

- How to create a FastAPI application.
- How to create a GET endpoint.
- What a decorator does in FastAPI.
- How to return a JSON response.
- How to run a FastAPI application.
- How to test an API using Swagger UI.

**Next Chapter:** Path Parameters and Query Parameters 🚀