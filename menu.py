"""
Menu Module

Provides functions for displaying the application's menus.

This module is responsible only for printing menu layouts.
"""


def display_main_menu():
    # Displays the main application menu
    print("============Employee Data Processing System============")
    print("1.Display All Employees")
    print("2.Search Employee by ID")
    print("3.Display Employees by Salary Range")
    print("4.Increase Employee Salary")
    print("5.Display Employee by Department")
    print("6.Employee with Minimum Experience")
    print("7.Exit")
    print("=======================================================\n")


def display_salary_increment_menu():
    # Displays the salary increment submenu
    print("============Preview Salary Increment============")
    print("1.All Employees")
    print("2.Employee by ID")
    print("3.Department")
    print("4.Minimum Salary Threshold")
    print("5.Salary Range")
    print("6.Return to Main Menu")
    print("=======================================================\n")
