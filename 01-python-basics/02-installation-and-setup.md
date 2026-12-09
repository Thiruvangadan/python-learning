# Installation and Development Environment

## 1. What Do We Need to Work with Python?

To write and execute Python programs, we need a few tools.

### Python Interpreter

The Python interpreter is the program that executes Python code.

It reads Python instructions and executes them.

### Code Editor – VS Code

Visual Studio Code (VS Code) is a code editor used to write, edit, debug and manage Python programs.

VS Code does not execute Python code by itself. It uses an installed Python interpreter to run programs.

### Terminal

A terminal allows us to execute commands directly.

For example:

```powershell
python --version
```

### pip

`pip` is Python's package installer. It allows us to install external libraries and packages.

For example:

```powershell
python -m pip install requests
```

---

## 2. Checking Python Installation

After installing Python, we can verify the installation using the terminal.

```powershell
python --version
```

This displays the Python version available through the `python` command.

Example output:

```text
Python 3.x.x
```

On Windows, we can also use:

```powershell
py --version
```

The `py` command uses the Windows Python launcher.

### Finding Python's Location

```powershell
where.exe python
```

This displays the location of the Python executable found through PATH.

To find the Python launcher:

```powershell
where.exe py
```

To list Python installations detected by the launcher:

```powershell
py -0p
```

---

## 3. Understanding Python Commands

Different operating systems may use different commands to execute Python.

| Command | Common Usage |
|---|---|
| `python` | Windows, macOS and Linux |
| `python3` | Commonly used on Linux and macOS |
| `py` | Windows Python launcher |

The available commands depend on how Python is installed and configured.

### Selecting a Specific Python Version

On Windows, if Python 3.12 is installed, we can use:

```powershell
py -3.12 --version
```

This selects Python 3.12 through the Windows launcher.

---

## 4. What Is PATH?

PATH is an environment variable that stores a list of directories.

When we execute a command such as:

```powershell
python --version
```

Windows searches the directories listed in PATH to locate the executable.

If Python's installation directory is not configured correctly in PATH, the `python` command may not work even if Python is installed.

---

## 5. Understanding pip

`pip` is the standard package installer for Python.

Python provides built-in functionality, but developers often need additional libraries to perform specific tasks.

For example, the `requests` library helps us make HTTP requests.

### Installing a Package

```powershell
python -m pip install requests
```

### Checking an Installed Package

```powershell
python -m pip show requests
```

### Checking pip Version

```powershell
python -m pip --version
```

**Why use `python -m pip` instead of just `pip`?**

It runs pip through the selected Python interpreter, helping ensure that packages are installed for the Python version we intend to use.

---

## 6. VS Code and Python

VS Code is a code editor that can be configured for Python development.

Useful extensions include:

- **Python:** Provides Python language support, running and debugging features.
- **Pylance:** Provides intelligent code completion, type checking and code navigation.
- **Python Debugger:** Provides debugging support.

### Selecting a Python Interpreter

1. Open VS Code.
2. Open the Command Palette using `Ctrl + Shift + P`.
3. Search for `Python: Select Interpreter`.
4. Select the Python installation or virtual environment you want to use.

The selected interpreter determines which Python environment VS Code uses for supported Python operations.

---

## 7. Running a Python File

Create a file named:

```text
hello.py
```

Add the following code:

```python
print("Hello, Python!")
```

Open the VS Code terminal and execute:

```powershell
python hello.py
```

Output:

```text
Hello, Python!
```

We can also run the file using the Run button provided by the Python extension.

---

## 8. Quick Revision

| Concept | Meaning |
|---|---|
| Python Interpreter | Executes Python code |
| VS Code | Code editor |
| Terminal | Executes system commands |
| pip | Installs Python packages |
| PATH | Helps the operating system locate executables |
| Python Launcher (`py`) | Helps select Python versions on Windows |

## 9. Practical Tasks

- [ ] Check the installed Python version.
- [ ] Check whether the Python launcher works.
- [ ] Locate the Python executable.
- [ ] Check the pip version.
- [ ] Verify the Python extension in VS Code.
- [ ] Select the correct Python interpreter.
- [ ] Create and execute `hello.py`.

---
