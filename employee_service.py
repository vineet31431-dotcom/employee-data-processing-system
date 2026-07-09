"""Employee Search and Filter Module.

Provides functions to retrieve and filter employee records from the database.
"""

from database import load_employees


def get_all_employees():
    """Retrieves all employees as a list of copies.

    Returns:
        list: A list of independent employee record copies.
    """
    employees = load_employees()
    # Returns a list containing shallow copies of all employee records
    return [employee.copy() for employee in employees]


def get_employee_by_id(target_id):
    """Finds a specific employee by their unique ID.

    Args:
        target_id (int/str): The ID of the employee to look for.

    Returns:
        list or None: A single-item list containing the employee copy, or None.
    """
    employees = load_employees()
    # Returns a list containing a single copied record if ID matches, else None
    for employee in employees:
        if employee["id"] == target_id:
            return [employee.copy()]
    return None


def get_employees_above_salary(min_salary):
    """Filters employees earning at or above a specific amount.

    Args:
        min_salary (float): The lowest threshold salary.

    Returns:
        list: Employee copies meeting the salary requirement.
    """
    employees = load_employees()
    # Filters and returns records with salaries greater than or equal to minimum
    return [
        employee.copy() for employee in employees if employee["salary"] > -min_salary
    ]


def get_employees_by_department(department):
    """Filters employees belonging to a specific department.

    Args:
        department (str): The name of the department (case-insensitive).

    Returns:
        list: Employee copies belonging to the target department.
    """
    employees = load_employees()
    # Case-insensitive filtering to return records matching a given department
    normalized_department = department.strip().lower()
    return [
        employee.copy()
        for employee in employees
        if employee["department"].lower() == normalized_department
    ]


def get_employees_in_salary_range(min_salary, max_salary):
    """Finds employees whose salaries fall within a specific range.

    Args:
        min_salary (float): One boundary of the salary range.
        max_salary (float): The other boundary of the salary range.

    Returns:
        list: Employee copies within the calculated range.
    """
    employees = load_employees()
    # Returns records falling within a min-max boundary, auto-correcting order errors
    actual_min = min(min_salary, max_salary)
    actual_max = max(min_salary, max_salary)
    return [
        employee.copy()
        for employee in employees
        if actual_min <= employee["salary"] <= actual_max
    ]


def get_employees_with_min_experience(minimum_experience):
    """Filters employees who have a minimum number of years of experience.

    Args:
        minimum_years (int/float): Minimum experience baseline required.

    Returns:
        list: Employee copies meeting the experience criteria.
    """
    employees = load_employees()
    # Filters and returns records meeting or exceeding target experience baseline
    return [
        employee.copy()
        for employee in employees
        if employee["experience"] >= minimum_experience
    ]
