"""
Input Helper Module

Provides reusable functions for validating user input.

These functions keep prompting until valid input is entered,
preventing the application from crashing due to invalid values.
"""


def get_int(prompt):
    """Prompt the user until a valid integer is entered.

    Args:
        prompt (str): Message displayed to the user.

    Returns:
        int: The validated integer entered by the user.
    """
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid Input! Please enter an integer number.")


def get_float(prompt):
    """Prompt the user until a valid floating-point number is entered.

    Args:
        prompt (str): Message displayed to the user.

    Returns:
        float: The validated floating-point number entered by the user.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter a valid decimal number.")


def get_non_empty_string(prompt):
    """Prompt the user until a non-empty string is entered.

    Leading and trailing whitespace is removed before validation.

    Args:
        prompt (str): Message displayed to the user.

    Returns:
        str: A validated non-empty string.
    """
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("Input cannot be empty! Please enter a valid string.")


def get_yes_no(prompt):
    """Prompt the user until a valid yes/no response is entered.

    Accepted responses are "yes", "y", "no", and "n"
    (case-insensitive).

    Args:
        prompt (str): Message displayed to the user.

    Returns:
        bool: `True` for "yes"/"y" and `False` for "no"/"n".
    """
    while True:
        response = input(prompt).strip().lower()
        if response in ("yes", "y"):
            return True
        if response in ("no", "n"):
            return False

        print("Invalid Input! Please Enter yes or no.")
