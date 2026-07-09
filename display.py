"""Employee Presentation Module.

Handles formatting and printing employee records nicely to the console.
"""

import formatter


def display_employee_cards(employee_list, title=""):
    """Prints formatted visual cards for a list of employees.

    Args:
        employee_list (list or dict): One or more employee records to display.
        title (str, optional): Heading text shown at the top of the display block.
    """
    # Exit early if the input list is completely empty
    if not employee_list:
        print("❌ No Employee found.")
        return

    # Automatically convert a single dictionary input into a list structure
    if isinstance(employee_list, dict):
        employee_list = [employee_list]

    # print each formatted employee card
    print(f"========== {title} ============")
    for employee in employee_list:
        print(f"{formatter.format_employee_card(employee)}\n")
    print("===================================")
