class Student:
    def __init__(self, name, student_id, email, age, department, marks=None):
        self.name = name
        self.student_id = student_id
        self.__email = email      
        self.age = age
        self.department = department
        self.__marks = marks if marks is not None else []
    def display_info(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Email:", self.__email)
        print("Age:", self.age)
        print("Department:", self.department)
    def calculate_result(self, *marks):
        if len(marks) > 0:
            self.__marks = marks
        if len(self.__marks) == 0:
            return "No marks available"
        total = sum(self.__marks)
        average = total / len(self.__marks)
        if average >= 40:
            result = "Pass"
        else:
            result = "Fail"
        return f"Average: {average:.2f}, Result: {result}"
    def get_student_type(self):
        return "General Student"
class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age,
                 department, semester, marks=None):
        super().__init__(name, student_id, email, age, department, marks)
        self.semester = semester
    def get_student_type(self):
        return "Undergraduate Student"
    def display_info(self):
        super().display_info()
        print("Semester:", self.semester)
class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age,
                 department, research_topic, marks=None):
        super().__init__(name, student_id, email, age, department, marks)
        self.research_topic = research_topic
    def get_student_type(self):
        return "Graduate Student"
    def display_info(self):
        super().display_info()
        print("Research Topic:", self.research_topic)
student1 = Student(
    "ming xi", "S101", "mingXi@gmail.com",
    20, "CSE", [80, 75, 90]
)
student2 = UndergraduateStudent(
    "Ariana", "S102", "ariana@gmail.com",
    21, "CSE", 5, [70, 85, 90]
)
student3 = GraduateStudent(
    "Gigi", "S103", "gigi@gmail.com",
    25, "CSE", "Artificial Intelligence", [85, 90, 95]
)
print("      Student 1      ")
student1.display_info()
print("Student Type:", student1.get_student_type())
print("Result:", student1.calculate_result())
print("\n    Student 2      ")
student2.display_info()
print("Student Type:", student2.get_student_type())
print("Result:", student2.calculate_result())
print("\n      Student 3      ")
student3.display_info()
print("Student Type:", student3.get_student_type())
print("Result:", student3.calculate_result())
print("\n    Calculate Result with Different Marks    ")
print(student1.calculate_result(60, 70, 80, 90))
