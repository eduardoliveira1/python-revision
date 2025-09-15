from models.people import People
from models import course
from models.course import Course

class Student(People):
    def __init__(self, name, age, email, enrollment, course): #enrollment == matrícula
        super().__init__(name, age, email)
        self.enrollment = enrollment
        self.course:Course = course

    def __str__(self):
        return f"{super().__str__()}, enrollment: {self.enrollment}, course: {self.course.name}"
    


student = Student("Vitor", 20, "vitor@hotmail.com", 2024109404035, course.ads)
secondStudent = Student("Eduardo", 19, "edu@gmail.com", 2024109404001, course.ads)

course.ads.addStudent(student)
course.ads.addStudent(secondStudent)

allStudents = [student, secondStudent]
# print(student)


# to run this code, this is the command: python3 -m models.student