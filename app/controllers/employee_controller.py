from app.services.employee_service import EmployeeService

class EmployeeController:

    def __init__(self, view):
        self.view = view
        self.service = EmployeeService()

    def load_employees(self):
        data = self.service.get_all()
        self.view.render_employee_table(data)

    def add_employee(self, full, email, phone, addr, user_id):
        self.service.add(full, email, phone, addr, user_id)
        self.load_employees()

    def update_employee(self, emp_id, full, email, phone, addr):
        self.service.update(emp_id, full, email, phone, addr)
        self.load_employees()

    def delete_employee(self, emp_id):
        self.service.delete(emp_id)
        self.load_employees()
