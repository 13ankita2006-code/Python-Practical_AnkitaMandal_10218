
class Employee:
    def __init__(self, name, department, base_salary):
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Department: {self.department}")


class FullTimeEmployee(Employee):
    def __init__(self, name, department, base_salary, hra, da, bonus):
        super().__init__(name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, name, department, base_salary, hourly_rate, hours_worked):
        super().__init__(name, department, base_salary)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, name, department, base_salary, stipend, attendance_factor):
        super().__init__(name, department, base_salary)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


# Creating mixed employee objects
employees = [
    FullTimeEmployee("Ananya", "IT", 30000, 8000, 5000, 4000),
    PartTimeEmployee("Rahul", "Library", 0, 500, 40),
    Intern("Priya", "AI Lab", 0, 15000, 0.9),
    FullTimeEmployee("Amit", "Accounts", 40000, 10000, 6000, 5000),
    PartTimeEmployee("Sneha", "Admin", 0, 400, 30)
]

# Polymorphic Monthly Payroll Report
print("\n========== UNIVERSITY MONTHLY PAYROLL REPORT ==========")

total_expenditure = 0

for employee in employees:
    employee.display_details()
    salary = employee.calculate_salary()

    print(f"Employee Type: {employee.__class__.__name__}")
    print(f"Monthly Salary: Rs. {salary:.2f}")
    print("-" * 50)

    total_expenditure += salary

print(f"Total Employees: {len(employees)}")
print(f"Total Monthly Payroll Expenditure: Rs. {total_expenditure:.2f}")
print("======================================================")
