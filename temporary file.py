class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("name:", self.name)
        print("roll No:", self.roll_no)



student = Student("John", 2)
student.display()
