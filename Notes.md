# Installation setup
- Visit [python.org](https://www.python.org/)
- click on **Download**
- Here you will see two things:
    1. Python Install Manager
        - It's a tool that helps you install and manage Python versions.
        - You can install multiple Python versions.
        - You can switch between versions.
        - It helps manage Python installations and launchers.
        - Think of it as a `manager for Python versions`.

    2. Python 3.13.2
        - This is an actual Python interpreter/runtime.
        - It executes your Python code.
        - You can install packages using `pip`.
        - You can use it for scripting, automation, backend development, AI/ML, etc.
    
    Install Python Install Manager, then install a Python runtime through it.

- Download and install.

# Command difference
- On `macOS` and `Linux` use `python3`
- On `windows` use `python`

## Why the difference?
- **Windows**: Python is commonly invoked using `python`. The Python Install Manager also provides the `py` launcher.

- **macOS**: `python3` is commonly used because `python` may be absent or refer to another installation.

- **Linux**: `python3` is standard because some distributions historically reserved `python` for Python 2.

```bash
# Check Python version
python --version
python3 --version

# Windows Python launcher
py --version

# Check pip
python -m pip --version
python3 -m pip --version
```


# Online Python Compilers and Development Environments

Python can be written and executed using online compilers, cloud-based notebooks, or locally installed development environments.

## 1. Online Python Compilers

These allow you to write and execute Python code directly in a browser without installing Python locally.

- **OnlineGDB**
  - Online compiler and debugger.
  - Supports Python and other programming languages.
  - Useful for basic Python practice and debugging.
  - Website: https://www.onlinegdb.com/online_python_compiler

## 2. Cloud-Based Python Notebooks

### Google Colab

- Browser-based Jupyter Notebook environment.
- No local Python installation required.
- Supports data science, machine learning and AI.
- Offers free computing resources with usage limits.
- Allows you to write and execute Python code in notebook cells.
- Website: https://colab.research.google.com/

## 3. Python Distribution and Package Management

### Anaconda

Anaconda is a Python distribution that includes Python, package management tools and libraries commonly used in data science.

It has two popular distributions:

#### A. Anaconda Distribution

- Comes with many pre-installed libraries.
- Includes Anaconda Navigator (GUI).
- Suitable for data science and machine learning.
- Requires more disk space.

Website: https://www.anaconda.com/

#### B. Miniconda

- Minimal installation of Conda.
- Includes Python, Conda and essential dependencies.
- Allows you to install only the packages you need.
- Requires less disk space.
- Suitable for developers who prefer managing their environments manually.

Website: https://www.anaconda.com/docs/getting-started/miniconda/main

## 4. Quick Comparison

| Tool | Category | Local Installation |
|---|---|---|
| OnlineGDB | Online compiler | No |
| Google Colab | Cloud-based notebook | No |
| Anaconda | Python distribution | Yes |
| Miniconda | Minimal Python distribution | Yes |

## 5. Which One Should You Use?

- **Basic Python practice:** OnlineGDB
- **Python, AI/ML and Data Science:** Google Colab
- **Local Python development:** Python + VS Code
- **Advanced environment and package management:** Miniconda or Anaconda

> **Important:** Anaconda and Miniconda are not online Python compilers. They are tools for installing and managing local Python environments.


# First Python Program

- Python files use the `.py` extension.
- Python follows `snake_case` as the preferred naming convention for variables and functions.
- The `print()` function is used to display output on the screen.

## Hello World Program

```python
print("Hello World!")
```

**Output:**
```text
Hello World!
```

## Important Points

- `print()` is a built-in Python function.
- Parentheses `()` are used to pass arguments to the function.
- Strings can be enclosed in single quotes (`' '`) or double quotes (`" "`).
- A semicolon (`;`) at the end of a Python statement is optional and generally not used.


# Functions in Python (`def`)

- We use the `def` keyword to define a function in Python.
- A function is a reusable block of code that performs a specific task.
- Functions help us avoid code duplication and improve code organization.

## 1. Defining and Calling a Function

```python
# Declaring/defining a function
def function_name(param1, param2):
    # Function body
    # Code to execute

# Calling/invoking a function
function_name(arg1, arg2)
```

### Example

```python
# Function definition
def greet_user(user_name):
    print("Hello " + user_name)

# Function call
greet_user("Shiv Singh")
```

**Output:**
```text
Hello Shiv Singh
```

### Important Terminology

- `def`: Keyword used to define a function.
- `greet_user`: Function name.
- `user_name`: Parameter (variable that receives a value).
- `"Shiv Singh"`: Argument (actual value passed to the function).
- Indentation: Defines the function body in Python.
- Function call: Executes the function.

## 2. Importing a Function from Another File

- Python allows us to import functions defined in another Python file.
- We use the `from` and `import` keywords to import a specific function.
- A Python file that can be imported is called a module.

### Syntax

```python
from module_name import function_name

function_name(argument1, argument2)
```

### Example

Suppose we have two Python files:

**File 1: `hello_world.py`**

```python
def greet_user(user_name):
    print("Hello " + user_name)
```

**File 2: `main.py`**

```python
# Importing a function from another module
from hello_world import greet_user

# Calling the imported function
greet_user("Ajeet Singh")
```

**Output:**
```text
Hello Ajeet Singh
```

### Important Points

- `hello_world.py` is the module.
- `greet_user` is the function being imported.
- `main.py` imports and calls the function.
- Both files should be in the same directory for this example to work directly.
- The `.py` extension is omitted when importing a module.

## 3. Alternative Import Syntax

We can also import the entire module.

```python
import hello_world

hello_world.greet_user("Ajeet Singh")
```

Here, we use the module name followed by the dot (`.`) operator to access its function.


