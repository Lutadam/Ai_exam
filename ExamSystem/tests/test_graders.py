"""Smoke-test every subject's grading graph against a few sample answers.

Run directly: `uv run python tests/test_graders.py`
Not a pytest suite (no asserts) - it prints scores/feedback for a human to
eyeball. Add a new subject's smoke test by adding an entry to
SAMPLES_BY_MODULE below; the module name must match a key in
grader.model_router.SUPPORTED_MODULES.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from grader.model_router import route_model
from tests.grading_helpers import run_single_stage

SAMPLES_BY_MODULE = {
    "C Programming Module": [
        {
            "question": "What is a pointer in C?",
            "model_answer": "A pointer is a variable that stores the memory address of another variable.",
            "student_answer": "It's a variable that holds the address of another variable."
        },
        {
            "question": "Explain the difference between stack and heap memory.",
            "model_answer": "Stack is used for static memory allocation, heap for dynamic allocation.",
            "student_answer": "Stack memory is for function calls and local variables, heap is for dynamic memory allocation."
        },
        {
            "question": "Write a C program to find the factorial of a given number using recursion.",
            "model_answer": "#include <stdio.h>\n\nint factorial(int n) {\n    if (n == 0) {\n        return 1;\n    } else {\n        return n * factorial(n - 1);\n    }\n}\n\nint main() {\n    int num;\n    scanf(\"%d\", &num);\n    printf(\"Factorial of %d is %d\\n\", num, factorial(num));\n    return 0;\n}",
            "student_answer": "#include <stdio.h>\n\nint fact(int n) {\n    if (n == 1) {\n        return 1;\n    } else {\n        return n * fact(n - 1);\n    }\n}\n\nint main() {\n    int n;\n    scanf(\"%d\", &n);\n    printf(\"%d\\n\", fact(n));\n    return 0;\n}"
        },
    ],
    "Database Module": [
        {
            "question": "Explain 3NF in database normalization.",
            "model_answer": "",
            "student_answer": "3NF removes transitive dependencies and helps reduce redundancy."
        },
        {
            "question": "What is a foreign key in relational databases?",
            "model_answer": "",
            "student_answer": "A foreign key links two tables and enforces referential integrity."
        },
    ],
    "Python Programming": [
        {
            "question": "What is a Python list and how is it used?",
            "model_answer": "A list is a collection data type that is ordered and mutable. Lists are used to store multiple items in a single variable.",
            "student_answer": "Python list is a data structure that holds items. You can change the list after creation."
        },
        {
            "question": "Write a Python function to calculate the factorial of a number using recursion.",
            "model_answer": "def factorial(n):\n    if n == 0:\n        return 1\n    else:\n        return n * factorial(n-1)",
            "student_answer": "def fact(num):\n    if num == 0:\n        return 1\n    else:\n        return num * fact(num-1)"
        },
    ],
    "Risk management": [
        {
            "question": "Define 'risk appetite' in risk management.",
            "model_answer": "",
            "student_answer": "Risk appetite means how much risk the company is willing to take to reach its goal."
        },
        {
            "question": "What is the difference between inherent risk and residual risk?",
            "model_answer": "",
            "student_answer": "Inherent risk is original risk, residual risk is what's left after controls."
        },
        {
            "question": "List three common risk response strategies.",
            "model_answer": "",
            "student_answer": "Avoid risk, transfer risk, accept risk."
        },
    ],
    "OOP Java Module": [
        {
            "question": "What is inheritance in Java?",
            "model_answer": "Inheritance in Java is a mechanism where one class inherits the fields and methods of another class using the 'extends' keyword, promoting code reuse.",
            "student_answer": "Inheritance is when a class acquires the properties and behaviors of another class."
        },
        {
            "question": "Explain polymorphism in Java.",
            "model_answer": "Polymorphism in Java allows methods to be defined in such a way that they can operate on objects of different classes, typically through method overriding or method overloading.",
            "student_answer": "Polymorphism allows methods to do different things based on the object it is acting upon."
        },
    ],
}


if __name__ == "__main__":
    for module_name, samples in SAMPLES_BY_MODULE.items():
        graph = route_model(module_name)
        run_single_stage(graph, samples, label=module_name)
