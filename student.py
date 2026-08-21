class student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("name:", self.name)
        print("age:", self.age)
        print("course:", self.course)   

student1 = student("John", 20, "Computer Science")
student1.display()