# Strategy & Factory Design Patterns in Python

This repository contains a super-simplified example of the Strategy and Factory design patterns in action, using Python.

## Description
**Strategy** is a behavioral design pattern used to encapsulate logic (referred to as a "strategy") that is bound to a shared interface. This is typically implemented with an abstract base class used to define the interface that other Strategy subclasses will extend from implementing their own logic for that strategy's execution. The base class can also define any shared resources (properties, API clients, methods, etc.) that all strategies should have access to.

**Factory** is a creational design pattern used to manage decision-making logic about creation of different objects, typically those that are bound to a shared interface (such as the concrete subclasses that extend an abstract parent class).

This application is a low-fidelity example of these design patterns being implemented together. The application defines some data for exporting a report and sending it to some destination. That data is used by the factory function to return and run the corresponding strategy.

## Purpose / Benefits of the patterns used
The overarching benefit of implementing these design patterns is to **help complex code adhere to the Single Responsibility Principle** - by separating the logic for **deciding what to do** (into a factory) from the **action(s) being executed** (into separate classes).

Used together or separately*, applications benefitting from implementing these strategies will have:
- promoted maintainability - classes and functions with single responsibilities are easier to test in isolation.
- promoted scalability - implementing additional strategies is trivial and does not require changing the main application code (`main.py`). For this application, adding a new report exporting strategy is as easy as:
    1. defining the new `ExportStrategy` subclass to implement the specific business logic needed to export the new file format in the `run` method.
    2. adding logic to the `make_export_strategy(config)` factory function so it can return the new subclass according to the `config` passed to it.

While this example code is extremely simplified, a real production system may have much more complex logic implemented in the factory and individual strategies. That is where the pattern's benefits really shine. These patterns are highly applicable to "rule-based" systems that:
1. decide _what to do_ (based on some complex or large input data), and
2. execute some action

## Installation
Assumes UNIX, git, python3, and pip3 are installed
```bash
git clone git@github.com:s-meenaghan7/design-patterns-python-demo.git
cd design-patterns-python-demo

# create and activate a venv if you wish
python3 -m venv .venv && source .venv/bin/activate

python main.py
```
Running `python main.py` without making any changes to the file should print:
```
Exporting report as uncompressed CSV to s3
Successfully exported CSV report!
```

## Explanations / FAQ

**Q: Why Python?**
- **A:** I developed a business process automation in a previous role of mine at work, which was originally written in Python. Therefore, I wanted to use the same language to provide an example of how I refactored that automation using these design patterns.

**Q: Is the abc module even necessary?**
- **A:** Technically? No, you do _not_ need to use the `abc` module when implementing the Strategy pattern in Python. This is due to Python's **duck-typing** features. Rather than having an abstract base class (ABC) that other subclasses extend from explicitly, you can be sure that objects are all treated the same **as long as they adhere to the same interface.** In other words: each class just needs to implement the same methods and properties of the base class to be treated like that base class. However, I prefer using the ABC to:
    - more strictly enforce the relationship between the Strategy subclasses and their parent
    - be able to illustrate how the Strategy pattern is typically implemented in other programming languages that support `abstract` classes, such as Java or TypeScript.
- It is worth noting that, while Python supports abstract class functionality through the `abc` module, errors implementing subclasses will be caught at **runtime**. This is in contrast to other languages (like Java) that will throw errors at compile time (such as failing to implement methods of a parent class in the child class). Type-hinting and/or linting VS Code extensions for Python may or may not help these issues be caught earlier.
