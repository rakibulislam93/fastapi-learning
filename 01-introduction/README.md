# Introduction to FastAPI 🚀

Welcome to the world of FastAPI!

In this section, we will learn what is FastAPI, why we use it, and how it works.

You do not need to know FastAPI before starting this journey. We will learn everything step by step with simple explanations and examples.

## 1. What is FastAPI?

FastAPI is a modern Python framework used to build APIs.

But what is an API?

API stands for **Application Programming Interface**.

An API allows two different applications to communicate with each other and share information.

Let's understand with a real-life example.

Imagine you are using a weather application on your phone. You want to know the current weather in Dhaka.

Here is what happens:

1. You open the weather application.
2. The application sends a request to a server.
3. The server collects the weather information.
4. The server sends the information back to your application.
5. You see the weather on your phone.

The API helps the application and server communicate with each other.

**FastAPI helps us build these APIs using Python.**

We can use FastAPI to build backend applications, REST APIs, and services that work with web or mobile applications.

## 2. Why Do We Use FastAPI?

There are many Python frameworks available for backend development. FastAPI is popular because it provides several useful features.

Let's understand some of them.

### 1. Easy to Learn

If you already know Python, learning FastAPI is relatively easy.

We can use normal Python functions to create API endpoints.

### 2. High Performance

FastAPI is designed for high performance.

It can handle many types of API requests efficiently.

### 3. Automatic API Documentation

FastAPI automatically creates API documentation for our application.

We do not need to write the documentation manually.

It provides an interactive interface where we can:

- See all available API endpoints.
- Understand what each endpoint does.
- Send API requests.
- Check API responses.

### 4. Data Validation

Sometimes users send incorrect data to our APIs.

For example, imagine an API expects a user's age as a number.

But someone sends `"hello"` instead of `25`.

FastAPI uses Pydantic to validate data and report invalid input.

This helps us receive the correct type of data.

### 5. Asynchronous Support

FastAPI supports asynchronous programming.

It is useful when our application needs to perform tasks such as:

- Calling external APIs.
- Reading data from a database.
- Working with files.

It helps us handle I/O operations efficiently.

## 3. How Does FastAPI Work?

Before building APIs, we should understand how a backend application works.

Let's imagine we have a mobile application that shows a user's profile.

The mobile application needs to get profile information from the backend.

Here is a simple workflow:

### Step 1: Client Sends a Request

The client can be a mobile application, web application, or browser.

It sends a request to the backend to get some information.

### Step 2: FastAPI Receives the Request

FastAPI receives the request and finds the correct API endpoint.

### Step 3: Backend Processes the Request

FastAPI runs the required Python code.

If necessary, it communicates with a database to get or save information.

### Step 4: FastAPI Sends a Response

After processing the request, FastAPI sends a response back to the client.

The response often contains JSON data.

**In simple words:**

Client → Request → FastAPI → Processing → Response → Client

## 4. FastAPI vs Django

Both FastAPI and Django are Python frameworks used for backend development.

However, they have different purposes and features.

| FastAPI | Django |
|---|---|
| Mainly used for building APIs. | Used for building complete web applications. |
| Lightweight and API-focused. | Comes with many built-in features. |
| Uses Pydantic for data validation. | Provides Django Forms and integrates with DRF serializers. |
| Provides automatic API documentation. | API documentation usually needs additional tools. |
| Supports asynchronous programming. | Supports both synchronous and asynchronous programming. |

### When Should We Use FastAPI?

- When we want to build APIs.
- When we need a lightweight API framework.
- When we want automatic API documentation.
- When we want to use asynchronous programming.

### When Should We Use Django?

- When we need a complete web framework.
- When we need built-in admin functionality.
- When we want many built-in features for our application.

**Remember:** Neither framework is always better than the other. The right choice depends on the project requirements.

## 5. Our First Look at FastAPI

Now let's look at a very simple FastAPI application.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello FastAPI"}
```

Let's understand this code step by step.

### Step 1: Import FastAPI

```python
from fastapi import FastAPI
```

First, we import the FastAPI class from the fastapi package.

We need this class to create our FastAPI application.

### Step 2: Create an Application

```python
app = FastAPI()
```

Here, we create a FastAPI application.

The `app` variable will be used to define our API endpoints.

### Step 3: Create an API Endpoint

```python
@app.get("/")
```

This is called a decorator.

It tells FastAPI that the function below should handle GET requests sent to the `/` URL path.

### Step 4: Create a Function

```python
def home():
    return {"message": "Hello FastAPI"}
```

This is a normal Python function.

When a client sends a GET request to `/`, FastAPI runs this function.

The function returns a dictionary containing a message.

FastAPI converts this dictionary into a JSON response.

### Expected Response

```json
{
    "message": "Hello FastAPI"
}
```

Congratulations! You have just seen your first FastAPI endpoint.

We will learn how to run this application in the next section.

---

## What Have We Learned?

After completing this introduction, you should understand:

- What FastAPI is.
- What an API is.
- Why we use FastAPI.
- How a client communicates with a backend.
- The basic differences between FastAPI and Django.
- What a simple FastAPI application looks like.

## Next Step

Now that we understand the basics of FastAPI, let's prepare our development environment.

In the next section, we will install FastAPI and learn how to run our first application.

**Keep learning, keep practicing! 🚀**