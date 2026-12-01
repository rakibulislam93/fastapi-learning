# 02. Environment Setup ⚙️

Before building APIs with FastAPI, we need to prepare our development environment.

In this chapter, we will install the required tools, create a Python virtual environment, install FastAPI, and run our first application.

Don't worry if you are a beginner. Follow each step carefully.

## 📚 Topics Covered

- Python Installation
- Checking Python Version
- Virtual Environment
- Activating and Deactivating Virtual Environment
- Installing FastAPI
- Understanding Uvicorn
- Creating a Project Structure
- Running a FastAPI Application
- Accessing API Documentation

---

## 1. Python Installation

FastAPI is a Python framework. So, we need to install Python before using FastAPI.

### Step 1: Download Python

Visit the official Python website:

https://www.python.org/downloads/

Download a recent stable Python version.

### Step 2: Install Python

Run the downloaded installer.

**Important for Windows users:**

During installation, make sure to check:

`Add Python to PATH`

Then click on Install Now.

This allows us to use Python from the terminal.

---

## 2. Check Python Version

After installing Python, we should check whether it is installed correctly.

Open your terminal or command prompt and run:

```bash
python --version
```

You may see an output like this:

```text
Python 3.x.x
```

The exact version may be different depending on your installation.

If the command does not work, try:

```bash
python3 --version
```

If you see a Python version, your installation is successful.

---

## 3. What is a Virtual Environment?

A virtual environment is an isolated Python environment for a project.

Let's understand with an example.

Imagine you are working on two Python projects:

- Project A needs Package Version 1.
- Project B needs Package Version 2.

If we install everything globally, package versions may conflict with each other.

A virtual environment solves this problem.

It allows each project to have its own packages and dependencies.

### Why Do We Use a Virtual Environment?

- To keep project dependencies separate.
- To avoid package version conflicts.
- To keep the global Python environment clean.
- To make projects easier to manage.

### Create a Virtual Environment

First, open your project directory in the terminal.

Run:

```bash
python -m venv venv
```

Here:

- `python` runs the Python interpreter.
- `-m` tells Python to run a module.
- `venv` is the built-in Python module used to create virtual environments.
- The last `venv` is the name of our environment folder.

After running this command, a folder named `venv` will be created.

---

## 4. Activate and Deactivate Virtual Environment

After creating a virtual environment, we need to activate it.

### Windows (Command Prompt)

```bash
venv\Scripts\activate
```

### Windows (PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
source venv/bin/activate
```

After successful activation, you may see something like this:

```text
(venv) C:\my-fastapi-project>
```

The `(venv)` means your virtual environment is active.

### Deactivate Virtual Environment

When you finish working, you can deactivate it using:

```bash
deactivate
```

This returns you to the normal terminal environment.

---

## 5. Install FastAPI

Now that our virtual environment is active, we can install FastAPI.

Run this command:

```bash
pip install "fastapi[standard]"
```

This installs FastAPI along with its standard optional dependencies.

These dependencies include tools commonly needed to develop and run FastAPI applications.

### Check FastAPI Installation

Run:

```bash
pip show fastapi
```

If FastAPI is installed correctly, you will see its package information.

---

## 6. What is Uvicorn?

Uvicorn is an ASGI server.

But what does that mean?

When we write a FastAPI application, we need a server to run that application and handle incoming HTTP requests.

Uvicorn does this job.

In simple words:

- FastAPI helps us build APIs.
- Uvicorn runs our FastAPI application.

### Install Uvicorn

If you installed `fastapi[standard]`, Uvicorn is already included.

You can also install it separately:

```bash
pip install "uvicorn[standard]"
```

### Check Uvicorn Installation

```bash
uvicorn --version
```

This command displays the installed Uvicorn version.

---

## 7. Create Your First Project Structure

Now let's create a simple FastAPI project.

Create a folder named:

```text
my-fastapi-project
```

Inside this folder, create the following file:

```text
my-fastapi-project/
│
├── venv/
│
└── main.py
```

**Note:** The `venv` folder is automatically created when we create our virtual environment.

We will write our FastAPI code inside `main.py`.

---

## 8. Create and Run Your First FastAPI Application

Open `main.py` and write the following code:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello FastAPI"}
```

Let's understand the code.

### Import FastAPI

```python
from fastapi import FastAPI
```

We import the FastAPI class from the fastapi package.

### Create an Application

```python
app = FastAPI()
```

We create a FastAPI application.

The `app` variable represents our application.

### Create an API Endpoint

```python
@app.get("/")
```

This decorator creates a GET endpoint for the root URL `/`.

### Create a Function

```python
def home():
    return {"message": "Hello FastAPI"}
```

When someone sends a GET request to `/`, this function runs.

It returns a Python dictionary.

FastAPI converts the dictionary into a JSON response.

### Run the Application

Open your terminal inside the project directory.

Make sure your virtual environment is active.

Run:

```bash
fastapi dev main.py
```

You should see that your development server has started.

### Open Your Application

Open your browser and visit:

http://127.0.0.1:8000

You should see:

```json
{
    "message": "Hello FastAPI"
}
```

Congratulations! Your first FastAPI application is running.

---

## 9. Access API Documentation

One of the best features of FastAPI is automatic API documentation.

FastAPI automatically generates interactive API documentation for our application.

After running your application, open the following URLs.

### Swagger UI

http://127.0.0.1:8000/docs

Swagger UI allows us to:

- See all available API endpoints.
- Understand API parameters.
- Send requests directly from the browser.
- Check API responses.

### ReDoc

http://127.0.0.1:8000/redoc

ReDoc provides another interface for viewing API documentation.

It presents API information in a clean and organized way.

Both documentation pages are generated automatically by FastAPI.

---

## 10. Common Problems and Solutions

### Problem 1: Python is not recognized

**Solution:**

Make sure Python is installed correctly and added to your system PATH.

### Problem 2: Virtual Environment is not activating

**Solution:**

Check that you are running the activation command from the correct project directory.

### Problem 3: FastAPI module not found

**Solution:**

Make sure your virtual environment is active and FastAPI is installed.

```bash
pip install "fastapi[standard]"
```

### Problem 4: Application is not running

**Solution:**

Check that:

- Your virtual environment is active.
- FastAPI is installed.
- Your `main.py` file exists.
- Your terminal is inside the correct project directory.

---

## 11. What Have We Learned?

After completing this chapter, you should be able to:

- Install Python.
- Check the Python version.
- Understand virtual environments.
- Create and activate a virtual environment.
- Install FastAPI.
- Understand the purpose of Uvicorn.
- Create a basic FastAPI project.
- Run a FastAPI application.
- Access Swagger UI and ReDoc.

---

## 12. Practice Tasks 📝

Try to complete these tasks yourself.

1. Install Python on your computer.
2. Create a new project folder named `student-api`.
3. Create a virtual environment named `venv`.
4. Activate your virtual environment.
5. Install FastAPI.
6. Create a file named `main.py`.
7. Create a GET endpoint at `/`.
8. Return this JSON response:

```json
{
    "message": "Welcome to FastAPI Learning",
    "status": "success"
}
```

9. Run your application.
10. Open Swagger UI and test your endpoint.

---

## 🎯 Chapter Complete!

Great job! You have successfully prepared your development environment and learned how to run your first FastAPI application.

You are now ready to explore FastAPI in more detail.

**Next Chapter:** Building Your First FastAPI Application 🚀

Keep learning, keep practicing!