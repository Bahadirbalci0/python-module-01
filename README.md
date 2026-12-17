*This project has been created as part of the 42 curriculum by bbalci.*

# Python Module 01: Object-oriented programming

[![CI](https://github.com/Bahadirbalci0/python-module-01/actions/workflows/ci.yml/badge.svg)](https://github.com/Bahadirbalci0/python-module-01/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)
![42 project](https://img.shields.io/badge/42-project-000000?logo=42&logoColor=white)

Object-oriented programming in Python, built up step by step around a garden simulation: from a single script to a class hierarchy with nested statistics classes.

## Exercises

| File | Topic |
|---|---|
| `ex0/ft_garden_intro.py` | Variables and the `__main__` guard |
| `ex1/ft_garden_data.py` | A first class with attributes and a method |
| `ex2/ft_plant_growth.py` | Methods that change an object's state |
| `ex3/ft_plant_factory.py` | Creating many objects from one class |
| `ex4/ft_garden_security.py` | Encapsulation: validated getters and setters |
| `ex5/ft_plant_types.py` | Inheritance: `Flower`, `Tree` and `Vegetable` |
| `ex6/ft_garden_analytics.py` | Nested classes, `@staticmethod` and `@classmethod` |

## Usage

```console
$ python3 ex4/ft_garden_security.py
=== Garden Security System ===
Plant created: Rose: 15.0cm, 10 days old

Height updated: 25cm
Age updated: 30 days

Rose: Error, height can't be negative
Height update rejected
Rose: Error, age can't be negative
Age update rejected

Current state: Rose: 25.0cm, 30 days old
```

## Class design in the final exercise

```mermaid
classDiagram
    Plant <|-- Flower
    Plant <|-- Tree
    Plant <|-- Vegetable
    Flower <|-- Seed
    Plant *-- Stats
    Stats <|-- TreeStats
    Tree *-- TreeStats
```

Each plant owns a `Stats` object that counts how often it grew, aged and was shown.
`Tree` extends it (as `Tree.Stats`) to count shade as well, so `display_stats`
works with any plant without checking its type.

## Tests

```bash
pip install -r tests/requirements.txt
pytest
```

The tests and `flake8` run on every push.

## About

Part of a series of Python modules completed at 42 Istanbul. This README, the tests and
the CI configuration were added with AI assistance after the module was completed.

**Bahadır Balcı** ([@Bahadirbalci0](https://github.com/Bahadirbalci0), `bbalci` at 42 Istanbul)
