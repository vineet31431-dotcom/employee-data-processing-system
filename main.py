"""
Main Module

Acts as the entry point of the Employee Data Processing System.
Displays menus, accepts user input, and coordinates different
modules based on the user's selected option.
"""

import display
import employee_service
import input_helper
import menu
import salary_workflow


def main():
    """Run the Employee Data Processing System."""

    while True:
        # Display the application's main menu
        menu.display_main_menu()

        user_choice = input_helper.get_int("Enter your choice: ")

        # Option 1: View all employee records
        if user_choice == 1:
            all_employees = employee_service.get_all_employees()
            display.display_employee_cards(all_employees)

        # Option 2: Search and display a single employee by ID
        elif user_choice == 2:
            employee_id = input_helper.get_int("Enter Employee ID: ")
            employee = employee_service.get_employee_by_id(employee_id)

            if employee:
                display.display_employee_cards(employee)
            else:
                print(f"❌ Employee with ID {employee_id} not found.\n")

        # Option 3: Search employees within a specific salary range
        elif user_choice == 3:
            minimum_salary = input_helper.get_int("Enter Minimum Salary: ")
            maximum_salary = input_helper.get_int("Enter Maximum Salary: ")

            employees = employee_service.get_employees_in_salary_range(
                minimum_salary,
                maximum_salary,
            )
            display.display_employee_cards(employees)

        # Option 4: Salary increment workflow
        elif user_choice == 4:
            
            salary_workflow.start_salary_workflow()

        # Option 5: View employees by department
        elif user_choice == 5:
            department_name = input_helper.get_non_empty_string(
                "Enter Department Name: "
            )

            employees = employee_service.get_employees_by_department(department_name)
            display.display_employee_cards(employees)

        # Option 6: View employees by minimum experience
        elif user_choice == 6:
            minimum_experience = input_helper.get_int(
                "Enter Minimum Years of Experience: "
            )

            if minimum_experience >= 0:
                employees = employee_service.get_employees_with_min_experience(
                    minimum_experience
                )
                display.display_employee_cards(employees)
            else:
                print("❌ Experience cannot be negative.")

        # Option 7: Exit application
        elif user_choice == 7:
            print("Thanks for using the Employee Data Processing System. Goodbye!")
            break

        # Handle invalid menu selections
        else:
            print("❌ Invalid option! Please choose a number between 1 and 7.\n")


if __name__ == "__main__":
    main()
