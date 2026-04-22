class Student:
    
    school = "ABC School"   # Class variable
    
    @classmethod
    def show_school(cls):
        print("School Name:", cls.school)

Student.show_school()