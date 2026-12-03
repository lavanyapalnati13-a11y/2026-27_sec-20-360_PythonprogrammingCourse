class Student:
    def __init__(self):
        self._age = 18
        self.__marks = 90

    def display(self):
        print("Age:", self._age)
        print("Marks:", self.__marks)

s = Student()
s.display()
