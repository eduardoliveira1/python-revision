class Course:
    def __init__(self, name:str):
        self.name:str = name 
        self.students = []

    def __str__(self):
        return self.name

    def listStudents(self):
        for student in self.students:
            if student is not None:
                print(f"\tStudent: {student.name} - Enrollment: {student.enrollment}")

    def addStudent(self, student):
        self.students.append(student)

ads = Course("Análise e Desenvolvimento de Sistemas")
ads.listStudents()

allCourses = [ads]