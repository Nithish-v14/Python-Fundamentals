class Student:
    def __init__(self, marks):
        self._marks = marks   # private variable

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self, value):
        if value >= 0:
            self._marks = value
        else:
            print("Marks cannot be negative")

s = Student(80)

print(s.marks)   # calling like variable
s.marks = 90     # setting value
print(s.marks)