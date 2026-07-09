"""
Formatter Module

Formats employee records into clean, readable profile cards
for terminal display.
"""


def format_employee_card(employees):
    # Returns a formatted employee profile card as a string.
    return (
        f"┌──────────────────────────────────┐\n"
        f"│ EMPLOYEE PROFILE: {employees['id']:<10}│\n"
        f"├──────────────────────────────────┤\n"
        f"  Name:        {employees['name']}\n"
        f"  Department:  {employees['department']}\n"
        f"  Salary:      ${employees['salary']:,}\n"
        f"  Experience:  {employees['experience']} years\n"
        f"└──────────────────────────────────┘"
    )
