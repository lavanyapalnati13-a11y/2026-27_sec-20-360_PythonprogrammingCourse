# Multiple Inheritance
class Father:
    def father(self):
        print("Father class")

class Mother:
    def mother(self):
        print("Mother class")

class Child(Father, Mother):
    pass

obj = Child()
obj.father()
obj.mother()

# Multilevel Inheritance
class A:
    def show(self):
        print("Class A")

class B(A):
    pass

class C(B):
    pass

obj2 = C()
obj2.show()
