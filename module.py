import time
import random
class student_entry:
    def __init__(self, name):
        self.name = name
        self.rollno = random.randint(1,22)
        filename = "students_data.txt"
        # time.sleep(0.5)
        # print(".",end="",flush=True)
        # print()
        time.sleep(2)
        print("Initializing the class value for student",end="")
        with open(filename,"a") as file:
            file.write(f"\nName: {self.name} | Roll Number: {self.rollno}")
        for _ in range(4):
            time.sleep(0.5)
            print(".",end="",flush=True)
        print()
        time.sleep(2)
        print("assigning the roll number for the student",end="")
        for _ in range(4):
            time.sleep(0.5)
            print(".",end="",flush=True)
        print()
        time.sleep(4)