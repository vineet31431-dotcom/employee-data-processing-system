"""Database Management Module.

Handles loading and saving employee data from a local JSON file.
"""

import json
import os

EMPLOYEE_FILE = "Employee-Data-Processing-System/employees.json"

def load_employees():
    """Loads all employee records from the JSON storage file.

    Returns:
        Returns:
    list[dict]: Employee records loaded from the JSON file.
        Returns an empty list if the file is missing or contains invalid JSON.
    """
    try:
        with open(EMPLOYEE_FILE, "r", encoding="utf-8") as json_file:
            return json.load(json_file)
    except (FileNotFoundError):
        # Returns an empty list if file doesn't exist or is corrupted JSON
        print("⚠ Unable to load employee data. Starting with an empty database.")
        return []
    
    except (json.JSONDecodeError):
        print("⚠ Employee database is corrupted. Starting with an empty database.")


def save_employees(employees):
    """Overwrites the JSON storage file with the updated employee records.

    Args:
        employees (list): The complete list of employee dictionaries to save.
    """
    try:
        # Proactively ensure the directory structure exists before writing
        dir_name = os.path.dirname(EMPLOYEE_FILE)
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name)

        with open(EMPLOYEE_FILE, "w", encoding="utf-8") as json_file:
            json.dump(employees, json_file, indent=4)
            
    except IOError as e:
        print(f"❌ Failed to save employee data: {e}")
