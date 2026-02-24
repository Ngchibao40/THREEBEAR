from app.db import get_connection
from app.models.employee_model import Employee

class EmployeeRepository:
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT EmployeeID, FullName, Phone, Position, Salary FROM Employees")
        rows = cursor.fetchall()
        conn.close()

        employees = []
        for row in rows:
            employees.append(Employee(
                employee_id=row.EmployeeID,
                full_name=row.FullName,
                phone=row.Phone,
                position=row.Position,
                salary=row.Salary
            ))
        return employees

    def add(self, full_name, phone, position, salary):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Employees (FullName, Phone, Position, Salary) VALUES (?, ?, ?, ?)",
            full_name, phone, position, salary
        )
        conn.commit()
        conn.close()

    def update(self, employee_id, full_name, phone, position, salary):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE Employees SET FullName=?, Phone=?, Position=?, Salary=? WHERE EmployeeID=?",
            full_name, phone, position, salary, employee_id
        )
        conn.commit()
        conn.close()

    def delete(self, employee_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Employees WHERE EmployeeID=?", employee_id)
        conn.commit()
        conn.close()
