import sqlite3

# Connect to the SQLite database file
connection = sqlite3.connect("employee_directory.db")
cursor = connection.cursor()
menu = ["Add employee", "View employees", "Update employee", "Delete employee", "Quit"]
menu_action = 0

print()
print("Welcome to the Employee Directory Database")

# Create the employees table if it does not already exist
def create_table():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        phone TEXT NOT NULL,
        department TEXT NOT NULL
    )
    """)
    connection.commit()

# Make sure that the user doesn't enter an empty input
def get_non_empty_input(prompt):
    value = input(prompt).strip()
    while value == "":
        print("Input cannot be blank.")
        value = input(prompt).strip()
    return value

# Add an employee to the database
def add_employee():
    print()
    name = get_non_empty_input("Employee name: ")
    email = get_non_empty_input("Email: ")
    phone = get_non_empty_input("Phone: ")
    department = get_non_empty_input("Department: ")

    cursor.execute(
        "INSERT INTO employees (name, email, phone, department) VALUES (?, ?, ?, ?)",
        (name, email, phone, department)
    )
    connection.commit()
    print("Employee added.")

# View all employees currently in the database
def view_employees():
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()

    if len(rows) == 0:
        print("\nNo employees found.")
        return False

    print("\nEmployees in database:")
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, Phone: {row[3]}, Department: {row[4]}")
    return True

# Update an employee that's already in the database
def update_employee():
    if not view_employees():
        return
    print()
    
    try:
        employee_id = int(input("Enter the ID of the employee to update: "))
    except ValueError:
        print("Please enter a valid integer ID.")
        return
    
    new_name = get_non_empty_input("Enter new name: ")
    new_email = get_non_empty_input("Enter the new email: ")
    new_phone = get_non_empty_input("Enter the new phone number: ")
    new_department = get_non_empty_input("Enter the new department: ")

    cursor.execute(
        "UPDATE employees SET name = ?, email = ?, phone = ?, department = ? WHERE id = ?",
        (new_name, new_email, new_phone, new_department, employee_id)
    )

    connection.commit()

    if cursor.rowcount == 0:
        print("No employee found with that ID.")
    else:
        print("Employee updated.")

# Remove an employee from the database
def delete_employee():
    if not view_employees():
        return
    print()
    
    try:
        employee_id = int(input("Enter the ID of the employee to delete: "))
    except ValueError:
        print("Please enter a valid integer ID.")
        return
    
    cursor.execute(
        "DELETE FROM employees WHERE id = ?",
        (employee_id,)
    )

    connection.commit()

    if cursor.rowcount == 0:
        print("No employee found with that ID.")
    else:
        print("Employee deleted.")

create_table()

# Main menu loop
while menu_action != 5:
    print()
    print("What action do you want to perform: ")

    for index in range(len(menu)):
        print(f"{index + 1}. {menu[index]}")

    try:
        menu_action = int(input("Please enter an action: "))
    except ValueError:
        print("Please input an integer between 1 and 5.")
        print()
        continue

    if menu_action < 1 or menu_action > 5:
        print("Invalid input.")
        print()
    elif menu_action == 1:
        add_employee()
        print()
    elif menu_action == 2:
        view_employees()
        print()
    elif menu_action == 3:
        update_employee()
        print()
    elif menu_action == 4:
        delete_employee()
        print()
    elif menu_action == 5:
        print("Goodbye")

connection.close()