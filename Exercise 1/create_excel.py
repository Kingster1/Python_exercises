import openpyxl
import random

names = ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Hannah", "Ian", "Jane"]
subjects = ["Math", "Science", "History", "Art", "Biology"]

def CreateStudentData(filename, num_students):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Student Marks"

    ws.append(["Name", "Subject", "Marks"])  #Header row

    num_students = min(num_students, len(names))
    selected_names = random.sample(names, num_students)

    #generate random data
    for name in selected_names:
        for subject in subjects:
            marks = random.randint(0, 100)
            ws.append([name, subject, marks])

    wb.save(filename+".xlsx")
    print(f"{filename}.xlsx created with entries for {num_students} students.")

#input and function call
if __name__ == "__main__":
    filename = input("Enter the filename (without extension): ")
    num_students = int(input("Enter the number of students(Max = 10): "))
    CreateStudentData(filename, num_students)