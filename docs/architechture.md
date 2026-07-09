# Project Architecture

## Overview

The Employee Data Processing System follows a modular architecture where each module has a single responsibility.

## Module Responsibilities

### main.py

Acts as the application's entry point.

Responsibilities:

- Display the main menu
- Read user input
- Coordinate modules

---

### menu.py

Displays all application menus.

---

### input_helper.py

Validates user input.

Provides reusable functions for:

- Integer input
- Float input
- Non-empty strings
- Yes/No confirmation

---

### employee_service.py

Contains employee search and filtering logic.

Functions include:

- Get all employees
- Search by ID
- Search by department
- Search by salary range
- Search by minimum experience

---

### database.py

Handles persistent storage.

Responsibilities:

- Load employee records
- Save updated employee records

Employee data is stored in a JSON file.

---

### business_logic.py

Contains salary increment calculations.

Responsibilities:

- Preview salary increments
- Apply confirmed increments

---

### salary_workflow.py

Coordinates the complete salary increment process.

Responsibilities:

- Display increment menu
- Collect increment percentage
- Preview changes
- Confirm changes
- Apply updates

---

### display.py

Prints employee information to the terminal.

---

### formatter.py

Formats employee records into readable profile cards.

---

## Dependency Graph

main.py

├── menu.py

├── input_helper.py

├── employee_service.py

│ └── database.py

├── salary_workflow.py

│ ├── business_logic.py

│ ├── employee_service.py

│ └── display.py

└── display.py

└── formatter.py

## Design Principles

- Separation of Concerns
- Single Responsibility Principle
- Modular Design
- Reusable Utility Functions