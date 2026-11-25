"""Business logic for the Corporate Management System."""

from dataclasses import dataclass


@dataclass
class Department:
    """Represents a corporate department."""

    dept_id: int
    name: str


@dataclass
class Employee:
    """Represents an employee assigned to a department."""

    emp_id: int
    name: str
    dept_id: int
    role: str


class CorporateManager:
    """Manages departments and employees in memory."""

    def __init__(self) -> None:
        self._departments: dict[int, Department] = {}
        self._employees: dict[int, Employee] = {}
        self._next_dept_id = 1
        self._next_emp_id = 1

    @staticmethod
    def _clean_text(value: str, field_name: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError(f"{field_name} cannot be empty.")
        return cleaned

    def _find_department_by_name(self, name: str) -> Department | None:
        target = name.casefold()
        for dept in self._departments.values():
            if dept.name.casefold() == target:
                return dept
        return None

    def add_department(self, name: str) -> Department:
        """Create a new department with a unique name."""
        cleaned_name = self._clean_text(name, "Department name")
        if self._find_department_by_name(cleaned_name) is not None:
            raise ValueError(f"Department '{cleaned_name}' already exists.")

        dept = Department(dept_id=self._next_dept_id, name=cleaned_name)
        self._departments[dept.dept_id] = dept
        self._next_dept_id += 1
        return dept

    def list_departments(self) -> list[Department]:
        """Return all departments ordered by ID."""
        return list(self._departments.values())

    def get_department(self, dept_id: int) -> Department:
        """Return a department by ID or raise ValueError if missing."""
        dept = self._departments.get(dept_id)
        if dept is None:
            raise ValueError(f"Department ID {dept_id} not found.")
        return dept

    def update_department(self, dept_id: int, new_name: str) -> Department:
        """Rename an existing department."""
        dept = self.get_department(dept_id)
        cleaned_name = self._clean_text(new_name, "Department name")
        existing = self._find_department_by_name(cleaned_name)
        if existing is not None and existing.dept_id != dept_id:
            raise ValueError(f"Department '{cleaned_name}' already exists.")

        dept.name = cleaned_name
        return dept

    def delete_department(self, dept_id: int) -> Department:
        """Delete a department if no employees are assigned to it."""
        dept = self.get_department(dept_id)
        if any(emp.dept_id == dept_id for emp in self._employees.values()):
            raise ValueError(
                f"Cannot delete '{dept.name}' while employees are assigned to it."
            )
        return self._departments.pop(dept_id)

    def add_employee(self, name: str, dept_id: int, role: str) -> Employee:
        """Add an employee to an existing department."""
        cleaned_name = self._clean_text(name, "Employee name")
        cleaned_role = self._clean_text(role, "Role")
        self.get_department(dept_id)

        emp = Employee(
            emp_id=self._next_emp_id,
            name=cleaned_name,
            dept_id=dept_id,
            role=cleaned_role,
        )
        self._employees[emp.emp_id] = emp
        self._next_emp_id += 1
        return emp

    def list_employees(self, dept_id: int | None = None) -> list[Employee]:
        """Return all employees, optionally filtered by department ID."""
        if dept_id is not None:
            self.get_department(dept_id)
            return [emp for emp in self._employees.values() if emp.dept_id == dept_id]
        return list(self._employees.values())

    def get_employee(self, emp_id: int) -> Employee:
        """Return an employee by ID or raise ValueError if missing."""
        emp = self._employees.get(emp_id)
        if emp is None:
            raise ValueError(f"Employee ID {emp_id} not found.")
        return emp

    def update_employee(
        self,
        emp_id: int,
        name: str | None = None,
        dept_id: int | None = None,
        role: str | None = None,
    ) -> Employee:
        """Update one or more fields of an existing employee."""
        emp = self.get_employee(emp_id)
        new_name = (
            self._clean_text(name, "Employee name") if name is not None else emp.name
        )
        new_role = self._clean_text(role, "Role") if role is not None else emp.role
        if dept_id is not None:
            self.get_department(dept_id)
            new_dept_id = dept_id
        else:
            new_dept_id = emp.dept_id

        emp.name = new_name
        emp.dept_id = new_dept_id
        emp.role = new_role
        return emp

    def delete_employee(self, emp_id: int) -> Employee:
        """Remove an employee by ID."""
        self.get_employee(emp_id)
        return self._employees.pop(emp_id)
