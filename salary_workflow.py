"""Salary Increment Workflow Module.

Orchestrates the step-by-step process of previewing and confirming salary hikes.
"""

import display
import input_helper
import business_logic
import menu
import employee_service

def run_salary_increment_workflow(employee_list, target_name):
    """Manages the user interface flow for giving employees a salary raise.

    Displays current salaries, prompts for a valid percentage, shows a
    before-and-after preview, and asks for confirmation before saving.

    Args:
        employee_list (list): The list of employee records to update.
        target_name (str): The name or group label of the target employees.
    """
    # Orchestrates the process of calculating, previewing, and committing wage increases
    print(f"======={target_name} =======")
    display.display_employee_cards(employee_list, "Current Salaries")

    while True:
        percentage = input_helper.get_float("Enter Increment Percentage: ")
        if 0 < percentage <= 100:
            break
        print("❌ Invalid entry! Please enter a value between 0.1 and 100.\n")

    preview_incremented_salary = business_logic.preview_salary_increment(
        employee_list, percentage
    )
    display.display_employee_cards(
        preview_incremented_salary, "Preview Incremented Salary"
    )

    if input_helper.get_yes_no(f"Apply Increment to {target_name} (y/n): "):
        business_logic.apply_salary_increment(employee_list, percentage)
        display.display_employee_cards(employee_list, "Updated Employees")
        print(f"✅ Salaries successfully updated for {target_name}!")
    else:
        print("Cancelled Salary Increment.")

def start_salary_workflow():
    while True:
        menu.display_salary_increment_menu()
        salary_menu_choice = input_helper.get_int("Enter your choice: ")
        # Sub-Option 1: Increment for everyone
        if salary_menu_choice == 1:
            selected_employees = employee_service.get_all_employees()
            run_salary_increment_workflow(
                selected_employees, "All Employees"
            )
        # Sub-Option 2: Increment for a specific employee ID
        elif salary_menu_choice == 2:
            employee_id = input_helper.get_int("Enter Employee ID: ")
            employee = employee_service.get_employee_by_id(employee_id)
            if employee:
                run_salary_increment_workflow(
                    employee, f"Employee ID {employee_id}"
                )
            else:
                print(f"❌ Employee with ID {employee_id} not found.")
        # Sub-Option 3: Increment for an entire department_name
        elif salary_menu_choice == 3:
            selected_department = input_helper.get_non_empty_string(
                "Enter department Name: "
            )
            selected_employees = employee_service.get_employees_by_department(
                selected_department
            )
            if not selected_employees:
                print(f"❌ No employees found in {selected_department}.")
                continue
            run_salary_increment_workflow(
                selected_employees, f"{selected_department} Department"
            )
        # Sub-Option 4: Increment for employees earning above a baseline
        elif salary_menu_choice == 4:
            minimum_salary = input_helper.get_int("Enter Minimum Salary Bracket: ")
            selected_employees = employee_service.get_employees_above_salary(
                minimum_salary
            )
            if not selected_employees:
                print(f"❌ No employees found earning above ${minimum_salary}.")
                continue
            run_salary_increment_workflow(
                selected_employees, f"Employees earning ${minimum_salary}+"
            )
        # Sub-Option 5: Increment for employees within a salary range
        elif salary_menu_choice == 5:
            minimum_salary = input_helper.get_int("Enter Minimum Salary: ")
            maximum_salary = input_helper.get_int("Enter Maximum Salary: ")
            selected_employees = employee_service.get_employees_in_salary_range(
                minimum_salary, maximum_salary
            )
            if not selected_employees:
                print(
                    f"❌ No employees found between ${minimum_salary} and ${maximum_salary}."
                )
                continue
            run_salary_increment_workflow(
                selected_employees,
                f"Salary Range {minimum_salary}-{maximum_salary}",
            )
        # Sub-Option 6: Return to main menu
        elif salary_menu_choice == 6:
            break

 