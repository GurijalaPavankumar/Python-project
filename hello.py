class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)


s1 = Student("Pavan", 85)   # object
s1.display()
s2 = Student("raj",95)
s2.display()