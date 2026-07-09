"""Business Logic Module.

Handles calculating and saving employee salary increments.
"""

import database
import copy

def preview_salary_increment(employees, increment_percent):
    """Calculates prospective salaries without changing the original data.

    Args:
        employees (list): Current list of employee dictionaries.
        increment_percent (float): Percentage to increase salaries by.

    Returns:
        list: A new list with updated salary figures.
    """
    # Returns a deep copy of employees with calculated prospective salaries
    preview_employees = copy.deepcopy(employees)

    for employee in preview_employees:
        employee["salary"] = round(
            employee["salary"] * (1 + increment_percent / 100), 2
        )

    return preview_employees


def apply_salary_increment(preview_employees, increment_percent):
    """Permanently saves the salary increments to the database."""
    all_employees = database.load_employees()

    # Create a fast O(1) lookup dictionary for the preview employees
    preview_lookup = {emp["id"]: emp for emp in preview_employees}

    # Update salaries in a single pass over the database records
    for employee in all_employees:
        emp_id = employee["id"]

        if emp_id in preview_lookup:
            # Calculate the new rounded salary
            new_salary = round(employee["salary"] * (1 + increment_percent / 100), 2)

            # Update both the database record and the preview list in-place
            employee["salary"] = new_salary
            preview_lookup[emp_id]["salary"] = new_salary

    database.save_employees(all_employees)
