# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 3
# Question Number: 3.2

# University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = base_salary * hra_pct / 100
        self.da = base_salary * da_pct / 100
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 90 else self.attendance_pct / 100
        return self.base_salary * factor


employees = [
    FullTimeEmployee(101, "Rahul", "CSE", 60000, 20, 10, 5000),
    FullTimeEmployee(102, "Meera", "Maths", 55000, 20, 10, 3000),
    PartTimeEmployee(201, "Karan", "Physics", 500, 80),
    PartTimeEmployee(202, "Sneha", "English", 450, 60),
    Intern(301, "Aman", "CSE", 12000, 95),
    Intern(302, "Pooja", "Library", 10000, 80),
]

print("=" * 66)
print("MONTHLY PAYROLL REPORT".center(66))
print("=" * 66)
print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<18}{'Salary (Rs.)':>12}")
print("-" * 66)
total = 0
for e in employees:                       # polymorphism: same call, different behaviour
    sal = e.calculate_salary()
    total += sal
    print(e.display_info() + f"{sal:>12,.2f}")
print("-" * 66)
print(f"{'TOTAL EXPENDITURE':<48}{total:>12,.2f}")
