import time
import random
number_of_students = int(input("Enter the number of students you want to enter into the datafile = "))
class student_entry:
    def __init__(self, name):
            self.name = name
            self.rollno = random.randint(1,22)
            turns = 0
            filename = "students_database.txt"
            while(number_of_students >= turns):
                if(number_of_students == turns):
                    break
                print("Creating the database for the students",end="")
                for _ in range(4):
                    time.sleep(0.5)
                    print(".",end="",flush=True)
                print()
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
                turns += 1