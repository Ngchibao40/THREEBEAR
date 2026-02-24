from app.models.employee_model import Employee
from app.repository.employee_repository import EmployeeRepository

class EmployeeService:

    def __init__(self):
        self.repo = EmployeeRepository()

    def get_all(self):
        return self.repo.get_all()

    def add(self, full, email, phone, addr, user_id):
        emp = Employee(0, full, email, phone, addr, user_id)
        self.repo.insert(emp)

    def update(self, emp_id, full, email, phone, addr):
        emp = Employee(emp_id, full, email, phone, addr, None)
        self.repo.update(emp)

    def delete(self, emp_id):
        self.repo.delete(emp_id)
