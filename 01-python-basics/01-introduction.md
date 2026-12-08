1.1 What is Python?
Python is a high-level, general-purpose, interpreted programming language known for its simple syntax and readability.

Let's understand each part of that definition.
1. High-level programming language
A high-level programming language allows developers to write instructions using syntax that is relatively easy for humans to understand.

For example, consider this Python code:
a = 10
b = 20
result = a + b
print(result)

Output:
30

You can understand what the program does without dealing directly with processor instructions or memory addresses.

Compare this with machine code, which consists of binary instructions that a processor can execute.

Why does this matter?
- Easier to read and write.
- Faster development.
- Less need to manage low-level hardware details.
- Easier code maintenance.

2. General-purpose programming language
A general-purpose language isn't restricted to one particular type of application.

Python can be used for:
- Web development.
- Automation and scripting.
- Artificial Intelligence and Machine Learning.
- Data Science.
- Backend development.
- Cybersecurity tools.
- Desktop applications.
- Scientific computing.
For example, Python is used in web frameworks like Django and FastAPI.

3. Interpreted programming language
Python is commonly described as an interpreted language because developers execute Python source code through a Python interpreter rather than directly compiling it into a standalone native executable themselves.

However, there's an important technical detail:
In the standard CPython implementation, Python source code is generally compiled into bytecode first, and that bytecode is executed by the Python virtual machine.

We'll explore this properly later.
Remember: Interpreted doesn't mean Python never compiles code.

1.2 Why was Python created?
Python was created by Guido van Rossum.
Development started in the late 1980s, and Python was first publicly released in 1991.
The primary goal was to create a programming language that was:
- Easy to read.
- Easy to learn.
- Powerful and flexible.
- Suitable for general-purpose programming.
- Designed to encourage clean and understandable code.
Python's design philosophy emphasizes readability and simplicity.

For example, compare:
# Python 
if age >= 18:    
  print("Eligible")

With a similar conditional in C:
if (age >= 18) {
    printf("Eligible");
}

Both accomplish the same task, but Python generally requires less syntax.

1.3 What makes Python popular?
Some important features:
Feature	Explanation
Simple syntax	Easy to read and understand
High-level	Hides many low-level implementation details
Dynamically typed	Variable types are determined at runtime
Object-oriented	Supports classes and objects
Cross-platform	Runs on Windows, Linux and macOS
Large ecosystem	Extensive libraries and frameworks
Open-source	Freely available and community-driven
Automatic memory management	Handles much memory allocation and cleanup automatically
Extensible	Can work with code written in languages like C and C++

We'll study these features individually throughout the documentation.

1.4 Where is Python used?
Web Development
Building websites, backend services and REST APIs using Django, Flask and FastAPI.

Artificial Intelligence and Machine Learning
Building intelligent systems, training models and working with AI libraries such as PyTorch and TensorFlow.

Data Science
Data analysis, visualization and processing using Pandas, NumPy and Matplotlib.

Automation and Scripting
Automating repetitive tasks, file operations, system administration and workflows.

Cybersecurity
Network automation, security testing and building security tools.

1.5 How does Python work internally?
This is an important concept because it helps us understand what happens when we execute a Python program.
Let's use CPython, the standard and most widely used Python implementation.

Python code execution flow

Python Source Code

hello.py

Python Compiler

Compiles source into bytecode

Bytecode

Intermediate instructions

Python Virtual Machine (PVM)

Executes the bytecode in CPython

Program Output

Let's understand each stage.
1. Source code
This is the Python code written by the developer.
print("Hello, Python!")

2. Compilation
CPython compiles the source code into an intermediate representation called bytecode.
Bytecode is not the same as machine code. It consists of instructions intended for the Python runtime.

3. Bytecode execution
The Python virtual machine executes those instructions.

4. Output
The program produces:
Hello, Python!

An important detail: CPython can cache compiled bytecode for imported modules in __pycache__ as .pyc files. It doesn't mean every Python script must produce a visible .pyc file.

We'll explore bytecode, memory management and the execution model in our advanced chapters.

1.6 Python implementations
Python is a programming language, but there are different implementations of it.
An implementation is a program that follows the Python language specification and executes Python code.

Some important implementations:
Implementation	Description
CPython	Standard implementation, written primarily in C
PyPy	Alternative implementation with a Just-In-Time (JIT) compiler
Jython	Python implementation running on the Java platform
IronPython	Python implementation for the .NET ecosystem
MicroPython	Lightweight implementation designed for microcontrollers and embedded devices

Which one should you learn?
Start with CPython. It's the default implementation most developers use, and it's what we'll use throughout this learning journey.

1.7 Advantages and limitations of Python
Advantages
- Beginner-friendly syntax.
- Large community and ecosystem.
- Extensive libraries and frameworks.
- Cross-platform compatibility.
- Rapid application development.
- Supports multiple programming paradigms.

Limitations
- Can be slower than compiled languages such as C and C++ for CPU-intensive tasks.
- Can consume more memory in certain workloads.
- Dynamic typing means some type-related errors are discovered only at runtime.
- Not generally the first choice for low-level hardware programming.
Python is not necessarily the best language for every situation. Choosing a language depends on the application's requirements.

1.8 Your first Python program
Let's write our first program.
Create a file named hello.py.
print("Hello, World!")
print("Welcome to Python Learning Hub!")

Output:
Hello, World!
Welcome to Python Learning Hub!

The print() function displays information on the screen.
Run it using your terminal:
python hello.py

On some systems, you may need:
python3 hello.py

We'll explore print() in detail when we reach Input and Output.

1.9 Chapter revision
Key takeaways
- Python is a high-level, general-purpose programming language.
- Guido van Rossum created Python.
- Python was first publicly released in 1991.
- Python supports multiple programming paradigms.
- CPython compiles source code into bytecode before executing it.
- Python has multiple implementations, including CPython and PyPy.
- Python is widely used in web development, AI, data science and automation.

Interview questions
1. What is Python?
2. Who created Python?
3. Why is Python called a high-level language?
4. Is Python compiled or interpreted?
5. What is bytecode?
6. What is CPython?
7. What is the difference between CPython and PyPy?
8. What are the advantages and limitations of Python?
9. Is Python dynamically typed?
10. What is the difference between source code, bytecode and machine code?

Practice exercises
1. Explain Python in your own words without looking at the documentation.
2. Write a Python program that prints your name and a welcome message.
3. Research one real-world application built using Python.
4. Explain the difference between CPython and PyPy.

Now let's add this to GitHub
Create this file inside your repository:
