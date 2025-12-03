import openpyxl

def evaluate_marks(filename):
    wb = openpyxl.load_workbook(filename)
    ws = wb.active

    results = {}

    # Read data and evaluate marks
    for row in ws.iter_rows(min_row=2, values_only=True):
        name, subject, marks = row

        if marks >= 50:
            grade = 'Pass'
        else:
            grade = 'Fail'

        if name not in results:
            results[name] = []
        
        results[name].append((subject, marks, grade))

        # Print individual subject results
    for student, subjects in results.items():
        print(f"Results for {student}:")
        for subject, _, grade in subjects:
            print(f"  {subject} : {grade} ")
        print()

# Input and function call
if __name__ == "__main__":
    filename = input("Enter the filename to evaluate (with .xlsx extension): ")
    print()
    evaluate_marks(filename)