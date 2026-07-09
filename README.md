# Employee Data Processing System

A Python console application for managing employee records stored in a JSON file.

I built this project to strengthen my Python fundamentals by creating a real-world console application. While developing it, I focused on writing clean, modular code, handling JSON files, validating user input, and organizing the project using clean code principles.

---

## Features

- View all employee records
- Search employees by Employee ID
- Filter employees by department
- Filter employees by minimum years of experience
- Filter employees within a salary range
- Preview salary increments before applying changes
- Apply and save salary updates to the JSON database
- Handle invalid user input gracefully
- Safely handle missing or corrupted JSON files

---

## Project Goals

The main goals of this project were to:

- Practice writing modular Python applications
- Improve problem-solving using functions
- Learn JSON file handling
- Implement reusable input validation
- Apply clean code principles
- Build a maintainable console application using only Python's Standard Library

---

## Technologies Used

- Python 3.x
- JSON
- Python Standard Library
  - `json`
  - `copy`
  - `os`
- Modular Programming

---

## What I Learned

Building this project helped me gain practical experience with:

- Organizing Python code into multiple modules
- Reading from and writing to JSON files
- Exception handling
- Input validation
- Separating business logic from presentation logic
- Writing reusable helper functions
- Refactoring code to improve readability
- Testing edge cases
- Measuring application performance

---

# Folder Structure

```text
employee-data-processing-system/
│
├── docs/                          # Project documentation
│   ├── architecture.md            # Project architecture
│   ├── manual_test_cases.md       # Manual testing scenarios
│   ├── testing_results.md         # Testing and performance results
│   └── screenshots/               # README screenshots
│       ├── main_menu.png
│       ├── display_employees.png
│       ├── search_by_id.png
│       ├── department_search.png
│       ├── salary_preview.png
│       └── salary_updated.png
│
├── tests/                         # Performance tests
│   └── test_performance.py
│
├── business_logic.py              # Salary calculation logic
├── database.py                    # JSON database operations
├── display.py                     # Display employee information
├── employee_service.py            # Employee search and filtering
├── employees.json                 # Employee database
├── formatter.py                   # Employee card formatting
├── input_helper.py                # User input validation
├── main.py                        # Application entry point
├── menu.py                        # Console menus
├── salary_workflow.py             # Salary increment workflow
│
├── .gitignore
├── LICENSE
└── README.md
```

---

# Module Overview

| Module | Responsibility |
|---------|----------------|
| `main.py` | Application entry point and program flow |
| `employee_service.py` | Employee searching and filtering |
| `business_logic.py` | Salary calculations and updates |
| `salary_workflow.py` | Salary increment workflow |
| `database.py` | Loading and saving employee data |
| `display.py` | Displaying employee information |
| `formatter.py` | Formatting employee profile cards |
| `input_helper.py` | User input validation |
| `menu.py` | Displaying application menus |

---

# Project Architecture

```text
                     main.py
                        │
        ┌───────────────┼───────────────┐
        │               │               │
        ▼               ▼               ▼
employee_service     display     salary_workflow
        │               │               │
        ▼               ▼               ▼
   database.py     formatter.py   business_logic
        │                               │
        └───────────────┬───────────────┘
                        ▼
                 employees.json
```

---

# How to Run

### 1. Clone the repository

```bash
git clone https://github.com/vineet31431-dotcom/employee-data-processing-system.git
```

### 2. Navigate to the project directory

```bash
cd employee-data-processing-system
```

### 3. Run the application

```bash
python main.py
```

---

# Requirements

- Python **3.9 or later**
- No third-party libraries

This project uses only Python's Standard Library.

---

# Screenshots

## Main Menu

![Main Menu](docs/screenshots/main_menu.png)

---

## Display All Employees

![Display Employees](docs/screenshots/display_employees.png)

---

## Search Employee by ID

![Search by ID](docs/screenshots/search_by_id.png)

---

## Department Search

![Department Search](docs/screenshots/department_search.png)

---

## Salary Increment Preview

![Salary Preview](docs/screenshots/salary_preview.png)

---

## Salary Updated Successfully

![Salary Updated](docs/screenshots/salary_updated.png)

---

# Testing

The application was manually tested for:

- Valid and invalid menu selections
- Employee ID search
- Department filtering
- Salary range filtering
- Experience filtering
- Salary increment workflow
- Input validation
- Missing JSON files
- Corrupted JSON files
- Duplicate employee IDs
- Performance using a dataset of **10,000 employee records**

For detailed test cases and results, see the files inside the **docs/** directory.

---

## Performance Results

| Operation | Dataset | Average Execution Time |
|-----------|---------:|----------------------:|
| Department Search | 10,000 employees | ~56 ms |
| Salary Search | 10,000 employees | ~30 ms |

---

# Known Limitations

- Employee data is stored in a local JSON file instead of a relational database.
- Duplicate employee IDs are not currently validated.
- The application is intended for single-user use and does not support concurrent file access.

---

# Future Improvements

Planned improvements include:

- Add employee records
- Update employee information
- Delete employee records
- Sort employees by salary, experience, or name
- Replace JSON storage with SQLite
- Display employee statistics
- Export employee reports to CSV
- Build a graphical user interface using Tkinter
- Add automated testing with `pytest`
- Refactor the project using Object-Oriented Programming (OOP)

---

# Documentation

Additional documentation is available in the **docs/** folder.

- `architecture.md`
- `manual_test_cases.md`
- `testing_results.md`

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

## Author

**Vineet**

This project was built as part of my Python learning journey to practice writing clean, modular, and maintainable code while working with file handling and console-based applications.