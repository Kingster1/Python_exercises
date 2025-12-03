import csv
import random

names = ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Hannah", "Ian", "Jane"]
subjects = ["Math", "Science", "History", "Art", "Biology"]

def CreateStudentData(filename, num_students):
    with open(filename + ".csv", mode='w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Subject", "Marks"])  # Header row

        num_students = min(num_students, len(names))
        selected_names = random.sample(names, num_students)

        #generate random data
        for name in selected_names:
            for subject in subjects:
                marks = random.randint(0, 100)
                writer.writerow([name, subject, marks])

#input and function call
if __name__ == "__main__":
    filename = input("Enter the filename (without extension): ")
    num_students = int(input("Enter the number of students(Max = 10): "))
    CreateStudentData(filename, num_students)
    print(f"{filename}.csv created with entries for {min(num_students,10)} students.")