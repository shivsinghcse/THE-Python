# 00 Installation setup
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


# 01 First Python Program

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


## Functions in Python (`def`)

- We use the `def` keyword to define a function in Python.
- A function is a reusable block of code that performs a specific task.
- Functions help us avoid code duplication and improve code organization.

### 1. Defining and Calling a Function

```python
# Declaring/defining a function
def function_name(param1, param2):
    # Function body
    # Code to execute

# Calling/invoking a function
function_name(arg1, arg2)
```

#### Example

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


# Python Inner Working

## 1. How `python chai.py` Runs

```text
Source File (chai.py)
        ↓
Compile to Byte Code
        ↓
Python VM (Virtual Machine)
        ↓
Execution
```

### Step 1: Compile to Byte Code

- Python first compiles human-readable source code into **Byte Code**.
- Byte Code is:
  - **Low level**
  - **Platform independent**
  - **Mostly hidden** — you don't normally see this step happen
  - **Runs faster** than re-parsing source code every time

### Step 2: Python VM

- The Byte Code is then executed by the **Python VM (Virtual Machine)**.

> **Key Idea:** Python is not purely interpreted line-by-line, and not compiled to machine code like C either.
> It is in between: **Compile to Byte Code → Interpret that Byte Code.**

---

## 2. `.pyc` and `__pycache__`

### What is `.pyc`?

- `.pyc` = **Compiled Python (Frozen Binaries)**
- Stored in a folder called **`__pycache__`**

### Example Filename

```text
hello_chai.cpython-312.pyc
```

| Part | Meaning |
| :--- | :--- |
| `hello_chai` | Original module name |
| `cpython` | Standard Python implementation (CPython) |
| `312` | Python version 3.12 |

### When is it Regenerated?

The cached `.pyc` is invalidated and regenerated when:

1.  **Source Change** — you edit the `.py` file
2.  **Python Version Change** — you upgrade / change Python version

### Important Rule

> **Works only for imported files**
> **Not for top level files**

- When you run `python chai.py` directly, Python compiles it **in memory** but does **not** save a `.pyc` for it.
- When `chai.py` **imports** another file like `hello_chai.py`, Python saves that imported file's Byte Code as a `.pyc` in `__pycache__`.
- Next time, Python can skip recompiling and start **faster**.

---

## Summary

Python caches compiled Byte Code for **imports** to make repeated runs faster, but the **top-level script** you run is always compiled fresh.




## Python Virtual Machine (PVM)
![PVM](./assets/pvm.png)

- PVM stands for **Python Virtual Machine**.
- It is the runtime engine responsible for executing Python bytecode.
- It contains an evaluation loop (also called the interpreter loop) that processes and executes bytecode instructions.
- It is commonly associated with the Python interpreter.

### 1. Bytecode

- Python source code is compiled into bytecode before execution.
- Bytecode is **NOT machine code**.
- Bytecode consists of Python-specific instructions.
- The Python Virtual Machine executes these instructions.

### 2. Python Implementations

Different implementations of Python include:

1. **CPython** – Standard and reference implementation of Python, written in C.
2. **Jython** – Python implementation that runs on the Java Virtual Machine (JVM).
3. **IronPython** – Python implementation for the .NET ecosystem.
4. **Stackless Python** – A Python implementation focused on lightweight task scheduling.
5. **PyPy** – Python implementation featuring a Just-In-Time (JIT) compiler.

**Important:** CPython is the standard implementation of Python.

### 3. Python Code Execution Flow

```text
Python Source Code (.py)
          |
          v
       Compiler
          |
          v
    Python Bytecode
          |
          v
 Python Virtual Machine
          |
          v
        Output
```

### 4. Important Points to Remember

- PVM executes Python bytecode.
- Bytecode is not native machine code.
- The evaluation loop processes bytecode instructions.
- CPython is the standard Python implementation.

![code execution](./assets/python-code-execution.jpg)

## Python Bytecode and Machine Code

### 1. What is the difference between Python Bytecode and Machine Code?

**Python Bytecode:**
- Contains Python-specific instructions.
- Generated from Python source code by the Python compiler.
- Executed by the Python Virtual Machine (PVM).
- Not directly executable by the CPU.

**Machine Code:**
- Contains processor-specific instructions.
- Executed directly by the CPU.
- Depends on the CPU architecture and instruction set.
- Represents instructions in binary form.

### Comparison

| Python Bytecode | Machine Code |
|---|---|
| Python-specific instructions | Processor-specific instructions |
| Executed by PVM | Executed directly by CPU |
| Generated from Python source code | Generated by native code compilation |
| Not directly executable by CPU | Directly executable by CPU |

**In short:**

- Bytecode → PVM → Execution
- Machine Code → CPU → Execution

---

### 2. Why does Python convert source code into bytecode instead of executing the source code directly?

Python converts source code into bytecode for the following reasons:

1. **Faster execution:** Bytecode is an intermediate representation that is easier for the Python Virtual Machine to execute than repeatedly processing the original source code.
2. **Code reusability:** Compiled bytecode can be cached and reused, avoiding unnecessary recompilation when the source code has not changed.
3. **Intermediate representation:** Bytecode provides an intermediate layer between Python source code and execution.
4. **Portability:** Bytecode is independent of the underlying CPU architecture, although compatibility depends on the Python implementation and version.

**In short:** Python converts source code into bytecode to provide an intermediate representation that can be efficiently executed by the Python Virtual Machine.

---

## 3. Is Python a Compiled Language or an Interpreted Language? Why?

Python is generally considered an **interpreted language**, but its execution process involves both compilation and interpretation.

### How Python executes code:

1. We write Python source code (`.py`).
2. Python compiles the source code into bytecode.
3. The Python Virtual Machine (PVM) executes the bytecode.
4. The program produces the output.

### Execution Flow

```text
Python Source Code (.py)
          |
          v
       Compiler
          |
          v
    Python Bytecode
          |
          v
 Python Virtual Machine
          |
          v
       Execution
```

### Interview-ready Answer

"Python is generally considered an interpreted language because its bytecode is executed by the Python Virtual Machine rather than being directly executed as native machine code. However, Python also involves a compilation step in which source code is converted into bytecode before execution."

**Important:** CPython, the standard Python implementation, uses this compile-and-execute approach.


# 02 - Python Shell

## 1. Python Shell

Python Shell is where you write and run Python line by line.

- **Windows IDLE:** Open IDLE, you get `>>>` prompt
- **Windows Command Prompt:** type `python`
- **MacOS and Linux:** type `python3`

This is called REPL: Read, Evaluate, Print, Loop.

```python
>>> 2 + 3
5
>>> print("chai")
chai
```

---

## 2. Modules

A module is pre-written code saved in a `.py` file, which you can reuse in another file.

### Creating a Module

File: `greet_user.py`
```python
user_1 = "Mark"
print(user_1)
```

File: `main.py`
```python
import greet_user
print(greet_user.user_1)
# Output: 
# Mark
# Mark
```

### Type of Module
- Pre defined module 
- User defined module

#### Pre defined module

Pre defined modules are the modules which comes with python eg:
- os
- sys etc.

#### User defined module
User defined modules are created by user.

File: `greet_user.py`
```python
user_1 = "Mark"
print(user_1)
```

File: `main.py`
```python
import greet_user
print(greet_user.user_1)
# Output: 
# Mark
# Mark
```


### Reloading a Module

If you edit a module after importing it, Python will still use the old version. You have to reload it.

```python
from importlib import reload
import greet_user

# After you edit and save greet_user.py
reload(greet_user)
print(greet_user.user_1)
# Output: 'Mark'
```

When you import `main`, Python shows where it found it:

```python
<module 'main' from 'D:\\Shiv Singh\\THE Python\\02 python shell\\main.py'>
```

### Built-in Modules

These are modules already given by Python, you just have to import them.

#### a) `os` Module - Talks to Your Operating System

```python
import os
os.getcwd()
```

`getcwd()` = get current working directory. It tells which folder Python is currently working in.

#### b) `sys` Module - Talks to Your Python System

```python
import sys
sys.platform
```

Output depends on your OS:

- Windows: `win32`
- MacOS: `darwin`
- Linux: `linux`

---

## 3. Errors

### a) NameError

```python
print(tea)
```

```
NameError: name 'tea' is not defined
```

**Meaning:** You used a variable that was never created.

**Fix:** Define before you use.

```python
tea = "masala chai"
print(tea)
```

### b) IndentationError

```python
for c in "chai":
print(c)
```

```
IndentationError: expected an indented block after 'for' statement on line 1
```

**Meaning:** After `for`, Python expected indented code, but you gave it without space.

**Fix:** Use indentation (4 spaces).

```python
for c in "chai":
    print(c)
```

Output:

```
c
h
a
i
```

Here `c` takes one character at a time from `"chai"`.

### c) AttributeError

```python
import greet_user
print(greet_user.user_1)
```

```
AttributeError: module 'greet_user' has no attribute 'user_1'
```

**Meaning:** The module `greet_user` does NOT have anything named `user_1`.

**Common reasons:**

1. Spelling mistake, like `user_1` or `User1`
2. You added `user1` in file but forgot to save
3. Python loaded old version, you need `reload(greet_user)`

# 03 - Mutable and Immutable
- In Python: **variables don't hold values, they hold references to objects**.

- **Mutable**:
    - **Can be changed in place, same object stays same**.
    - `List`, `Set`, `Dictionary`, `ByteArray` and `Array`
- **Immutable**:
    - **Cannot be changed in place, you have to create a new object**.
    - `Integers`, `Floating-point numbers`, `Boolean`, `Strings`, `Tuples`, `Frozen set` and `Bytes`.

![Mutable and Immutable](/assets/Mutable%20and%20Immutable.png)

> In Python, everything is an object. Even 10 and 'Shiv Singh' are objects living in memory. A variable is just a name tag pointing to one of those objects.

- In memory it first creates object of value.
- Then give the reference of object to variable.
```python
user_name = 'Shiv Singh' 
# 1.Creates an object 'Shiv Singh' in memory. 
# 2.Makes user_name point to it

# print(user_name)

user_name = 'Ashutosh'
# Strings are immutable, so Python cannot change 'Shiv Singh' into 'Ashutosh'.
# Instead it:
    # 1. Creates a new object 'Ashutosh' in memory
    # 2. Moves the user_name tag to point to the new object
    # 3. The old 'Shiv Singh' object is left alone, and later cleaned up if no one points to it
print(user_name)

x = 10
# 1. x = 10 -> x points to object 10
y = x
# 2. y = x -> y also points to object 10
print(x, y)
x = 15
# 3. x = 15 -> x moves to a new object 15, because ints are immutable. y is still pointing to 10.
print(x, y)
```

```py
a = [1, 2, 3]
b = a

a.append(4)
print(a) # [1, 2, 3, 4]
print(b) # [1, 2, 3, 4] <- b ALSO changed!
```

## Why? Lists are mutable.
`b` = `a` makes both point to the same list object. `append()` changes that object in place, it doesn't create a new one. So both names see the change.

> Immutable: Reassignment creates a new object.

>Mutable: Mutation changes the same object.


# 04 - Data Types / Object Types

> Everything in Python is an object, and each type has different rules for mutability, indexing, and use.

- Number : 134, 3.14, 3+4j, 0b111, Decimal(), Fraction()
- String : 'spam', "Bob's", b'a\x01c, u'sp\xc4m (Normal string, string with quote inside, bytes string, unicode string)
- List : [1, [2, 4, 'six'], 4.5], list(range(10))
- Tuple : (1, 'spam', 4, 'U'), tuple('spam'), namedtuple
- Dictionary : {'food': 'spam', 'taste': 'yum'}, dict(hours=10)
- Set : set('abc'), {'a', 'b', 'c'}
- File : open('egg.txt'), open(r'C:\ham.bin', 'wb')
- Boolean : True, False
- None : None
- Function, modules, classes

- Advance : Decorators, Generators, Iterators, MetaProgramming

```py
# number
print(12 + 13)
print(1.2 + 3.1)
print(2 + 1.0) # if any one operand is decimal number then result will be decimal number
print(2 ** 3) # `**` gives the power

import math # math library gives some predefine methods and properties like `pi`
print(math.pi)

import random # random library provide buitin methods
print(random.random()) # random float between 0.0 and 1.0

print(random.choice([1, 2, 3, 4])) # it gives the one random element from the list

# String

username = "Procoders"

print(len(username)) # gives the length of string

print(username[0])

# username[0] = 'A' # can not update string because strings are immutable it will give `TypeError: 'str' object does not support item assignment`

print(username[-1]) # when you give negative index it start counting from last index

print(username[1:3]) # it starts from 1st index goes to lastIndex-1

print(dir(username))


# list - Mutable, Ordered

mylist = [1, 2, 3]
print(mylist) # print entire list
print(len(mylist)) # gives length of list
print(mylist[2]) # gives the element at 2 index
mylist[0] = 99     # This WORKS. Lists can be changed, unlike strings/tuples

# dictionary - Key : Value

mydict = {'name':'Shiv', 'age': 23}

print(mydict)
print(mydict['name'])

# print(mydict['names']) # if key is not present it will throw `KeyError: 'names'`
# KeyError, because 'names' key doesn't exist
# Safer way: print(mydict.get('names')) -> returns None instead of crashing

# tuple

mytuple = (1, 2, 3)
print(mytuple[0])
# mytuple[0] = 99  # ERROR! Tuples are immutable like strings

```
> **One rule that ties it all together** : If you need to change it later, use a `list`, `dict`, or `set`. If it should never change, use a `tuple` or `string`.

## Comments in Python
### 1. Single-line comments
- Start with `#`. Everything after it on that line is ignored.
    ```python
    # This calculates the total price with tax
    total = price + (price * 0.18)

    print(total)  # You can also put a comment after code
    ```
### 2. Multi-line comments
- Python doesn't have a dedicated multi-line comment syntax like `/* */`, so you just use multiple `#` lines:
    ```python
    # This function is a bit tricky because
    # the API returns dates in two different formats,
    # so we normalize them before comparing.
    def get_date():
        ...
    ```
### 3. Docstrings (the "official" multi-line comment)
- Triple quotes `""" """` or `''' '''` create a string, but when placed as the `first line` inside a `function`, `class`, or `module`, Python treats it as `documentation`. It's `not ignored completely`, it's `stored` and you can access it with `help()`.
    ```python
    def add(a, b):
        """Add two numbers and return the result."""
        return a + b
    ```
- People also use triple quotes for a block comment, but technically it's just an unused string:

    ```py
        """
        This is a temporary block
        I'm disabling for testing
        """
    ```