Student Management System
Project Description:
This is a simple Student Management System developed using Python and Object-Oriented Programming (OOP) concepts.
The project manages student information such as name, student ID, email, age, and department. It supports two types of students: Undergraduate Students and Graduate Students.

Classes that are used is given below:
1. Student (Parent Class) :
The Student class contains the common attributes and methods shared by all students.
Attributes:
- name
- student_id
- email
- age
- department
Methods:
- display_info()
- calculate_result()
- get_student_type()

2. UndergraduateStudent (Child Class):
This class inherits from the Student class.

Additional Attribute:
- semester
It overrides the get_student_type() method to identify an undergraduate student.

3. GraduateStudent (Child Class):
This class also inherits from the Student class.
Additional Attribute:
- research_topic
It overrides the get_student_type() method to identify a graduate student.

 OOP Concepts Used
- Class and Object:Created classes and objects to represent different types of students.
- Attributes:Used attributes to store student information.
- Methods:Used methods to display information and calculate results.
- Inheritance:UndergraduateStudent and GraduateStudent inherit from the Student class.
- Polymorphism: The same method behaves differently depending on the student object.
- Method Overriding: Child classes override the get_student_type() method.
- Method Overloading:Used *args to allow the calculate_result() method to accept different numbers of arguments.
- Encapsulation:Used a private attribute (__email) to protect student email information.

Technologies used are-
- Python
- Object-Oriented Programming (OOP)

Author -
Prity Sarkar
