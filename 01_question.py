class Student:
    def __init__(self, *args,**kwargs):
        self.name: str = args[0]
        self.age: int = args[1]
        self.subjects: list = args[2]
        self.certification: dict = kwargs['certification']
        self.grade: str = None  

        
    def dispaly_student(self)-> dict:
        return {
            'name':self.name,
            'age':self.age,
            'subjects':self.subjects,
            'certification':self.certification
            
        }
        
    def cal_student_grade(self):
        average: int = sum(self.certification.values())/len(self.certification)
        if average >= 90:
            self.grade = "A+"
        elif average >= 80:
            self.grade = "A"
        elif average >= 70:
            self.grade = "B"
        elif average >= 60:
            self.grade = "C"
        elif average >= 50:
            self.grade = "D"
        else:
            self.grade = "F"
        return self.name, self.age, self.certification, self.grade
        
if __name__ == '__main__':
    students: list = list()
    while True:
        print("$"*40)
        print("1. Add a Student Details")
        print("2. Display all student details")
        print("3. Calculate Grade of Each Student")
        print("?. Exit")
        print("$"*40)
        choice: int = int(input("Enter a choice: "))
        print("*"*40)

        
        
        if choice == 1:
            name: str = input("Enter Student name : ")
            age: int = input("Enter age : ")
            subjects: list = input("Enter srudent's subjects separeted by comma: ").split(',')
            certification: dict = {}
            for subject in subjects:
                score: int = int(input(f'Enter score of {subject} :'))
                certification[subject.strip()] = score
            student = Student(name,age,subjects,certification=certification)
            students.append(student)
            print('\n')
            print("Student added succesfully !")
            print("\n")
        
        elif choice == 2:
            all_students: list = list()
            for student in students:
                student_details: dict = student.dispaly_student()
                all_students.append(student_details)
            for student in all_students:
                    print(' Student Details :')
                    print(f"@. Name : {student['name']}")
                    print(f"@. Age : {student['age']}")
                    print(f"@. Subjects :")
                    for sub in student['subjects']:
                            print(f"  {sub}")
                    print(f"@. Marks per Subjects : ")
                    for sub,mark in student['certification'].items():
                            print(f'  {sub}:{mark}')
                    print('-'*40)
            print("*"*40)
            print("\n")

                
        elif choice == 3:
            
            
            student_grades_and_details: list = list()
            for student in students:
                grade_and_details: tuple = student.cal_student_grade()
                student_grades_and_details.append(grade_and_details)
            #     print(grade_and_details)
            # print(student_grades_and_details)
            for student in student_grades_and_details:
                
                print(f'Student Details & Marksheet :')
                print(f"@ Name : {student[0]}")
                print(f"@ age : {student[1]}")
                print("@ Marks per Subjects :")
                for sub,marks in student[2].items():
                    print(f"{sub} : {marks}")
                print(f'@ Grade : {student[3]}')
                print('-'*40)
            print("*"*40)
            print("\n")
        
        elif choice == 4:
            break
        
        else:
            print("Invalid choice ! . Please enter a choice betweeen 1 --To-- 4")
                        
                    
                
        
                
        