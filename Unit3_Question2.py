# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 3
# Question : 3.2
"""University Employee & Payroll System (inheritance + polymorphism)."""


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<16}{self.department:<14}"
                f"{self.__class__.__name__:<18}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return super().display_info() + f"HRA {self.hra_pct}%, DA {self.da_pct}%, Bonus {self.bonus}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"{self.hours_worked} hrs @ {self.hourly_rate}/hr"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)

    def display_info(self):
        return super().display_info() + f"Stipend {self.base_salary}, attendance {self.attendance_pct}%"


staff = [
    FullTimeEmployee("E101", "Dr. Sharma", "Physics", 60000, 20, 10, 5000),
    FullTimeEmployee("E102", "Prof. Iyer", "Computer Sc.", 75000, 20, 10, 8000),
    PartTimeEmployee("E103", "Neha Verma", "Maths", 800, 60),
    PartTimeEmployee("E104", "Arjun Rao", "Computer Sc.", 950, 45),
    Intern("E105", "Kiran Das", "Physics", 12000, 90),
    Intern("E106", "Sana Khan", "Maths", 10000, 75),
]

width = max(len(e.display_info()) for e in staff) + 2
line = width + 12

print("=" * line)
print(f"{'MONTHLY PAYROLL REPORT':^{line}}")
print("=" * line)
print(f"{'ID':<6}{'Name':<16}{'Department':<14}{'Type':<18}{'Details':<{width - 54}}{'Salary':>12}")
print("-" * line)

total = 0
by_department = {}
for emp in staff:                       # polymorphic calls
    salary = emp.calculate_salary()
    total += salary
    by_department[emp.department] = by_department.get(emp.department, 0) + salary
    print(f"{emp.display_info():<{width}}{salary:>12,.2f}")

print("-" * line)
print(f"{'TOTAL MONTHLY EXPENDITURE':<{width}}{total:>12,.2f}")
print("\nDepartment-wise expenditure:")
for dept, amount in sorted(by_department.items()):
    print(f"  {dept:<14}{amount:>12,.2f}")
