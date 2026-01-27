import time
import random
class student_entry:
    def __init__(self, name):
        self.name = name
        self.rollno = random.randint(1,22)
        filename = "students_data.txt"
<<<<<<< HEAD
        time.sleep(2)
        print("Initializing the class value for student",end="")
=======
>>>>>>> 2149742 (Removed all the animation)
        with open(filename,"a") as file:
            file.write(f"\nName: {self.name} | Roll Number: {self.rollno}")
        print("Student added to database successfully.")