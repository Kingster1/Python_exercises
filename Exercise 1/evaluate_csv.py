import csv

def evaluate_marks(filename):
    with open(filename, mode='r') as f:
        reader = csv.DictReader(f)

        results = {}

        # Read data and evaluate marks
        for row in reader:
            name = row['Name']
            subject = row['Subject']
            marks = int(row['Marks'])

            if marks >= 50:
                grade = 'Pass'
            else:
                grade = 'Fail'

            if name not in results:
                results[name] = {}
        
            results[name][subject] = grade

        # Print individual subject results
        for student, subjects in results.items():
            print(f"Results for {student}:")
            for subject, grade in subjects.items():
                print(f"  {subject} : {grade} ")
            print()

# Input and function call
if __name__ == "__main__":
    filename = input("Enter the filename to evaluate (with .csv extension): ")
    print()
    evaluate_marks(filename)