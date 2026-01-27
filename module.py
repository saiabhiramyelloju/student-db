import time
import random
class student_entry:
    def __init__(self, name):
        self.name = name
        self.rollno = random.randint(1,22)
        filename = "students_data.txt"
        with open(filename,"a") as file:
            file.write(f"\nName: {self.name} | Roll Number: {self.rollno}")
        print("Student added to database successfully.")