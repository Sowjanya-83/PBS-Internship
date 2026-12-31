class Student:

    def __init__(self, name, age, course, marks):
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("Marks:", self.marks)


student1 = Student("Sowjanya", 23, "MCA", 85)
student2 = Student("Ananya", 22, "BCA", 90)
student3 = Student("Rahul", 24, "MCA", 75)

student1.display_details()
student2.display_details()
student3.display_details()
