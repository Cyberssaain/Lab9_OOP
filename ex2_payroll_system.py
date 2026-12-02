# ==========================================
# Activity 8 - Exercise 2: Employee Payroll System
# Name: Gerald Angelo Q. Cabiles
# ID Number: TUPM-26-1094
# GitHub: Cyberssaain
# Instructor: Engr. Gilfred Allen M. Madrigal
# ==========================================

class Employee:
    def __init__(self, name, hourly_rate, hours_worked):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def base_salary(self):
        regular_hours = min(self.hours_worked, 160)
        return regular_hours * self.hourly_rate

    def overtime_pay(self):
        if self.hours_worked > 160:
            overtime_hours = self.hours_worked - 160
            return overtime_hours * (self.hourly_rate * 1.5)
        return 0.0

    def total_salary(self):
        return self.base_salary() + self.overtime_pay()


class PayrollSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def print_payroll(self):
        print("\n--- Monthly Employee Payroll ---")
        for emp in self.employees:
            print(f"Employee: {emp.name}")
            print(f"  Total Hours Worked: {emp.hours_worked}")
            print(f"  Base Salary: P{emp.base_salary():.2f}")
            if emp.overtime_pay() > 0:
                print(f"  Overtime Pay (1.5x): P{emp.overtime_pay():.2f}")
            print(f"  Total Monthly Salary: P{emp.total_salary():.2f}")


def get_employee_count(prompt):
    while True:
        try:
            count = int(input(prompt).strip())
            if count >= 1:
                return count
            print("Invalid input. Enter at least 1 employee.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if value >= 0:
                return value
            print("Invalid input. Value cannot be negative.")
        except ValueError:
            print("Invalid input. Enter a valid number.")


def main():
    payroll = PayrollSystem()
    num_employees = get_employee_count("Enter the number of employees: ")

    for i in range(1, num_employees + 1):
        print(f"\nEmployee #{i}:")
        while True:
            name = input("  Name: ").strip()
            if name:
                break
            print("  Name cannot be empty.")

        hourly_wage = get_non_negative_float("  Hourly wage: ")
        hours_worked = get_non_negative_float("  Total hours worked: ")

        employee = Employee(name, hourly_wage, hours_worked)
        payroll.add_employee(employee)

    payroll.print_payroll()


if __name__ == "__main__":
    main()