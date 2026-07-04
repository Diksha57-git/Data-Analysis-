# Mean-Variance-Standard Deviation Calculator

This is a Python-based data analysis project created as part of the freeCodeCamp Data Analysis with Python certification. 

The program takes a list of nine numbers, converts it into a 3x3 matrix, and calculates key statistical metrics.

## What the Program Does

The module processes the data and outputs a dictionary containing the following metrics:
* **Mean** (Average)
* **Variance**
* **Standard Deviation**
* **Maximum Value**
* **Minimum Value**
* **Sum**

Each metric is calculated across three distinct dimensions of the data:
1. **Axis 0:** Along the columns
2. **Axis 1:** Along the rows
3. **Flattened:** Across the entire 3x3 grid

### Error Handling
The program includes built-in validation. If a list containing fewer or more than exactly 9 elements is passed into the function, it automatically raises a `ValueError`.

## Technologies Used
* **Python 3**
* **NumPy** (for optimized multi-dimensional array operations)
