import json
import os
import sys
import time

# Add the project root directory to Python's import path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

import database
import employee_service

# Temporary testing file path
TEMP_DATABASE = os.path.join(
    os.path.dirname(__file__),
    "temp_employees.json",
)

# --------------------------------------------------------------------
# Generate mock employee database (Dynamically controlled)
# --------------------------------------------------------------------
def generate_mock_database(total_records=10000):
    """Generate mock employee records for performance testing.

    Args:
        total_records (int): Number of employee records to generate.

    Returns:
        list[dict]: A list of mock employee dictionaries.
    """
    mock_data = [
        {
            "id": 101 + i,
            "name": (
                ["Vineet", "Rohan", "Pooja", "Anjali", "Sameer"][i % 5]
                if i < 5
                else f"{['Vineet', 'Rohan', 'Pooja', 'Anjali', 'Sameer'][i % 5]}_{i}"
            ),
            "department": ["AI", "Backend", "AI", "Frontend", "Backend", "QA"][i % 6],
            "salary": round(
                (50000 + ((i % 12) * 6000))
                * (1.2 if (i % 6) in [0, 2] else 1.0),
                2,
            ),
            "experience": (i % 12) + 1,
        }
        for i in range(total_records)
    ]
    
    print(f"✅ Generated temporary dataset: {len(mock_data)} employees.")
    return mock_data


# --------------------------------------------------------------------
# Benchmark Helper
# --------------------------------------------------------------------
def measure_speed(test_name, search_function, *args):
    """Measure the execution time of a search function.

    Args:
        test_name (str): Name of the benchmark being executed.
        search_function (Callable): Function to benchmark.
        *args: Positional arguments passed to the search function.
    """
    start_time = time.perf_counter()

    results = search_function(*args)

    elapsed = (time.perf_counter() - start_time) * 1000

    print(f"\n⏱ {test_name}")
    print(f"Matches Found : {len(results)}")
    print(f"Execution Time: {elapsed:.4f} ms")


# --------------------------------------------------------------------
# Main Test Runner
# --------------------------------------------------------------------
if __name__ == "__main__":

    print("\n--- PERFORMANCE TEST ---")

    # Generate the dataset using your new function
    mock_database = generate_mock_database(10000)

    # Save original database path
    original_database_path = database.EMPLOYEE_FILE

    # Tell database.py to use temporary data
    database.EMPLOYEE_FILE = TEMP_DATABASE

    # Write temporary database safely
    with open(TEMP_DATABASE, "w", encoding="utf-8") as file:
        json.dump(mock_database, file, indent=4)

    try:
        measure_speed(
            "Department Search (AI)",
            employee_service.get_employees_by_department,
            "AI",
        )

        measure_speed(
            "Salary Search ($100,000+)",
            employee_service.get_employees_above_salary,
            100000,
        )

    finally:
        # Clean up files completely even if code crashes
        if os.path.exists(TEMP_DATABASE):
            os.remove(TEMP_DATABASE)

        # Restore original path variables safely
        database.EMPLOYEE_FILE = original_database_path

        print("\n🧹 Temporary testing database removed.")
