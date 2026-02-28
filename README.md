# Calorie & Nutritional Intake Calculator

---

## Overview

**Diet Coach** is a modular calorie and nutritional intake calculator developed as an expansion of a DataCamp challenge project.

Originally designed as a single-function exercise, this project evolved into a structured, scalable Python application featuring modular architecture, clean separation of concerns, and dynamic data handling.

The application calculates total nutritional values based on user-provided food items and quantities using a JSON-based nutrition database.

---

## Objective

Build a robust `nutritional_summary()` function capable of:

- Processing food quantities (in grams)
- Calculating cumulative nutritional values
- Validating dataset integrity
- Handling missing food items gracefully

---

## Core Functionality

### `nutritional_summary(food_dict)`

### Input

A dictionary where:

- **Key** → Food name (`str`)
- **Value** → Quantity in grams (`int` or `float`)

### Example

```python
nutritional_summary({
    "Croissants, cheese": 150,
    "Orange juice, raw": 250
})
