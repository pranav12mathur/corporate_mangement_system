"""Console interface for the Corporate Management System."""

from logic import CorporateManager


def _prompt_int(prompt: str) -> int:
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError as exc:
        raise ValueError("Please enter a valid numeric ID.") from exc


def _print_departments(manager: CorporateManager) -> None:
    departments = manager.list_departments()
    if not departments:
        print("No departments found.")
        return
    print("\nDepartments:")
    for dept in departments:
        print(f"  [{dept.dept_id}] {dept.name}")


def _print_employees(manager: CorporateManager) -> None:
    employees = manager.list_employees()
    if not employees:
        print("No employees found.")
        return
    dept_names = {d.dept_id: d.name for d in manager.list_departments()}
    print("\nEmployees:")
    for emp in employees:
        dept_name = dept_names.get(emp.dept_id, "Unknown")
        print(f"  [{emp.emp_id}] {emp.name} | Role: {emp.role} | Dept: {dept_name} ({emp.dept_id})")


def _handle_add_department(manager: CorporateManager) -> None:
    name = input("Department name: ")
    dept = manager.add_department(name)
    print(f"Added department [{dept.dept_id}] {dept.name}.")


def _handle_update_department(manager: CorporateManager) -> None:
    _print_departments(manager)
    dept_id = _prompt_int("Department ID to update: ")
    new_name = input("New department name: ")
    dept = manager.update_department(dept_id, new_name)
    print(f"Updated department [{dept.dept_id}] to {dept.name}.")


def _handle_delete_department(manager: CorporateManager) -> None:
    _print_departments(manager)
    dept_id = _prompt_int("Department ID to delete: ")
    dept = manager.delete_department(dept_id)
    print(f"Deleted department [{dept.dept_id}] {dept.name}.")


def _handle_add_employee(manager: CorporateManager) -> None:
    if not manager.list_departments():
        print("No departments exist yet. Please add a department first.")
        return
    _print_departments(manager)
    name = input("Employee name: ")
    dept_id = _prompt_int("Department ID: ")
    role = input("Role / Title: ")
    emp = manager.add_employee(name, dept_id, role)
    print(f"Added employee [{emp.emp_id}] {emp.name}.")


def _handle_update_employee(manager: CorporateManager) -> None:
    _print_employees(manager)
    emp_id = _prompt_int("Employee ID to update: ")
    current = manager.get_employee(emp_id)
    print("Leave a field blank to keep its current value.")
    name_input = input(f"Name [{current.name}]: ").strip()
    dept_input = input(f"Department ID [{current.dept_id}]: ").strip()
    role_input = input(f"Role [{current.role}]: ").strip()

    dept_id = int(dept_input) if dept_input else None
    emp = manager.update_employee(
        emp_id,
        name=name_input if name_input else None,
        dept_id=dept_id,
        role=role_input if role_input else None,
    )
    print(f"Updated employee [{emp.emp_id}] {emp.name}.")


def _handle_delete_employee(manager: CorporateManager) -> None:
    _print_employees(manager)
    emp_id = _prompt_int("Employee ID to delete: ")
    emp = manager.delete_employee(emp_id)
    print(f"Deleted employee [{emp.emp_id}] {emp.name}.")


def main() -> None:
    """Run the interactive Corporate Management System CLI."""
    manager = CorporateManager()
    actions = {
        "1": _handle_add_department,
        "2": _print_departments,
        "3": _handle_update_department,
        "4": _handle_delete_department,
        "5": _handle_add_employee,
        "6": _print_employees,
        "7": _handle_update_employee,
        "8": _handle_delete_employee,
    }

    while True:
        print("\n=== Corporate Management System ===")
        print("1. Add Department")
        print("2. View Departments")
        print("3. Update Department")
        print("4. Delete Department")
        print("5. Add Employee")
        print("6. View Employees")
        print("7. Update Employee")
        print("8. Delete Employee")
        print("9. Exit")

        choice = input("Select an option (1-9): ").strip()
        if choice == "9":
            print("Goodbye!")
            break

        action = actions.get(choice)
        if action is None:
            print("Invalid option. Please choose 1-9.")
            continue

        try:
            action(manager)
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
