from database import connect_db

class Employee:
    def add_employee(self, name, department, salary):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO employees (name, department, salary) VALUES (?, ?, ?)",
            (name, department, salary)
        )
        conn.commit()
        conn.close()
        print("✅ Employee added successfully")

    def view_employees(self):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees")
        rows = cursor.fetchall()
        conn.close()

        if rows:
            for row in rows:
                print(row)
        else:
            print("⚠ No employees found")

    def update_salary(self, emp_id, salary):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE employees SET salary = ? WHERE emp_id = ?",
            (salary, emp_id)
        )
        conn.commit()
        conn.close()
        print("✅ Salary updated")

    def delete_employee(self, emp_id):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM employees WHERE emp_id = ?",
            (emp_id,)
        )
        conn.commit()
        conn.close()
        print("✅ Employee deleted")
