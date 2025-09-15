from models import student, course
import os

# aqui é o codigo do mini-desafio para rodar este codigo, rode o comando: python3 -m models.main, assim não terá erro de importação

while True:
    os.system('cls')
    os.system('clear')

    print(f"\nSystem of courses and students")
    print(f"Enter the number for an action to perform it:\n1. Register student\n2. Register course\n3. Add students to a course\n4. List courses and their respective students\n")
    res = int(input(f"Response: "))

    os.system('cls')
    os.system('clear')

    match res:
        case 1:
            print(f"Insert the data of the student: ")
            name = str(input(f"Name: "))
            age = int(input(f"Age: "))
            email = str(input(f"Email: "))
            enrollment = int(input(f"Enrollment: "))
            
            newStudent = student.Student(name, age, email, enrollment, course=None)
            student.allStudents.append(newStudent)
        
        case 2:
            nameCourse = input(f"Insert the name of the course: ")
            newCourse = course.Course(nameCourse)
            course.allCourses.append(newCourse)
            
        case 3:
            searchStudent = input(f"Search the student by name or enrollment: ")

            print(f"Results of search:")
            for s in student.allStudents:
                
                is_enrollment = str(s.enrollment).startswith(searchStudent)

                is_name = searchStudent.lower() in s.name.lower()

                if is_enrollment or is_name:
                    print(f"Student: {s.name} - Enrollment: {s.enrollment}")
                    addToCourse = input(f"\nDo you want to add this student to a course? (y/n) ")
                    if addToCourse.lower() == 'y':
                        searchCourse = input(f"Insert the name of course: ")
                        for c in course.allCourses:
                            if searchCourse.lower() in c.name.lower():
                                print(f"Course found:\n{c}")
                                if s in c.students:
                                    print(f"{s.name} is already in this course!")
                                else:       
                                    confirmAction = input(f"\nDo you want to add this student this course? (y/n) ")
                                    if confirmAction.lower() == 'y':
                                        c.addStudent(s)
                                        print(f"{s.name} was added to {c.name}!")
            
            

        case 4:
            print(f"All courses: ")
            for c in course.allCourses:
                print(f"\nCourse: {c}")
                c.listStudents()
                
            if c.students == []:
                print(f"\tNo students in this course.")
            input(f"\nPress enter to continue...")