
class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def calculate_tuition(self):
        if self.district_code == "I":
            return self.credits * 250
        else:
            return self.credits * 500


first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
district_code = input("Enter district code (I or O): ").upper()
credits = int(input("Enter enrolled credits: "))

student = Student(first_name, last_name, district_code, credits)

print("Student:", student.first_name, student.last_name)
print("District code:", student.district_code)
print("Credits:", student.credits)
print("Tuition owed: $", student.calculate_tuition())
