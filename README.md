# Virtual columns in pandas dataframe

Python utility designed to dynamically calculate and add new columns to a pandas DataFrame

## Table of contents

* [Technologies Used](#technologies-used)
* [Features](#features)
* [Validations](#validations)
* [Testing](#testing)
* [Possible Improvements](#possible-improvments)



## Technologies Used

* Python 3.13.12
* Pandas
* RE (Regular Expressions)
* Pytest 9.0.2

## Features

* Uses Regex to validate column names and the formula (role), mitigating potential code injection risks.

* Leverages df.eval() to process string formulas (e.g., "price * quantity") as executable code.

* Operates on a copy of the original DataFrame (df.copy()), ensuring that the input data remains unchanged.

* Includes a try-except block and validation checks that return an empty DataFrame in case of syntax errors or invalid characters, preventing application crashes.

## Validations

If any of the following validation rules are violated, it returns an **empty DataFrame**
* Column names must only contain letters (a-z, A-Z) and underscores.

* Role expression restricted to alphanumeric characters, underscores, spaces, and basic mathematical operators(+, -, * and more).

## Testing

The project includes a suite of unit tests covering various scenarios:

* **Basic operations:** Addition, subtraction, and multiplication.

* **Advanced operations:** Support for parentheses () and floating-point numbers.

* **Security Checks:** Verification that invalid characters (e.g., &, !) or unauthorized commands (e.g., import) are blocked.

* **Formatting:** Handling of extra spaces and leading/trailing whitespace in formulas.

How to test solution:
1. Install pytest:<br>
`pip install pytest`
2. Run pytest in directory of project files:<br>
`pytest`

## Possible improvments

* Adding support for exponentiation (**) and modulo (%) operations within the role parameter.


