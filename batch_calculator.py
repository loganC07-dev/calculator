"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide
import math


def process_calculation(operation, a_text, b_text):
    result = 0
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """

    allowedOperations = ["add", "subtract", "multiply", "divide"]

    operationTrimmed = operation.strip()
    a_textTrimmed = a_text.strip()
    b_textTrimmed = b_text.strip()

    if operationTrimmed not in allowedOperations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    try:
        a_textTrimmed = float(a_textTrimmed)
        b_textTrimmed = float(b_textTrimmed)
    except: 
        return ("ERROR", "", "INVALID_NUMBER")

    if operationTrimmed == "divide" and b_textTrimmed == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    if operationTrimmed == "add":
        result = add(a_textTrimmed, b_textTrimmed)
    elif operationTrimmed == "subtract":
        result = subtract(a_textTrimmed, b_textTrimmed)
    elif operationTrimmed == "divide":
        result = divide(a_textTrimmed, b_textTrimmed)
    elif operationTrimmed == "multiply":
        result = multiply(a_textTrimmed, b_textTrimmed)

    return ("OK", result, "")