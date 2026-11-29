
class Student:
    tuition_rates = {
        "I": 250,
        "O": 500,
        "X": 800,
        "G": 250
    }

    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def calculate_tuition(self):
        rate = Student.tuition_rates[self.district_code]
        return self.credits * rate


student1 = Student("Angela", "Padilla", "I", 12)
student2 = Student("Maria", "Lopez", "O", 12)
student3 = Student("John", "Smith", "X", 12)
student4 = Student("David", "Brown", "G", 12)

students = [student1, student2, student3, student4]

for student in students:
    print("Student:", student.first_name, student.last_name)
    print("District code:", student.district_code)
    print("Credits:", student.credits)
    print("Tuition owed: $", student.calculate_tuition())
    print("----------------------")
