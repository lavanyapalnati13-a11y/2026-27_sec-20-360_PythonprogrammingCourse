class Student:
    college = "RVR NRI University"

    def instance_method(self):
        print("Instance Method")

    @classmethod
    def class_method(cls):
        print("College:", cls.college)

    @staticmethod
    def static_method():
        print("Static Method")

s = Student()

s.instance_method()
Student.class_method()
Student.static_method()
