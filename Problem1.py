
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_bonus(self, bonus_rate):
        return self.salary * bonus_rate


name = input("Enter employee name: ")
salary = float(input("Enter employee salary: "))
bonus_rate = float(input("Enter bonus rate (example 0.10): "))

employee = Employee(name, salary)

bonus = employee.calculate_bonus(bonus_rate)

print("Employee:", employee.name)
print("Salary: $", employee.salary)
print("Bonus: $", bonus)
