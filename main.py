from database import create_table
from employee import Employee

def menu():
    print("\nEmployee Management System")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Salary")
    print("4. Delete Employee")
    print("5. Exit")

def main():
    create_table()
    emp = Employee()

    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Name: ")
            dept = input("Department: ")
            salary = float(input("Salary: "))
            emp.add_employee(name, dept, salary)

        elif choice == "2":
            emp.view_employees()

        elif choice == "3":
            emp_id = int(input("Employee ID: "))
            salary = float(input("New Salary: "))
            emp.update_salary(emp_id, salary)

        elif choice == "4":
            emp_id = int(input("Employee ID: "))
            emp.delete_employee(emp_id)

        elif choice == "5":
            print("👋 Exiting...")
            break

        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()
