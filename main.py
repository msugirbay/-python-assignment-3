import os
import csv
import json

# Task 1
class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        print(f"Error: {self.filename} not found. Проверь название файла!")
        return False

    def create_output_folder(self, folder='output'):
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")

#Task 2
class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("\nLoading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as f:

                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
            return []

    def preview(self, n=5):
        print(f"First {n} rows:")
        print("-" * 30)
        for row in self.students[:n]:

            print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")
        print("-" * 30)

#Task 3
class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        gpas = []
        high_performers_count = 0

        for s in self.students:
            try:

                val = float(s['GPA'])
                gpas.append(val)

                if val > 3.5:
                    high_performers_count += 1
            except ValueError:

                continue

        if not gpas:
            return {}


        avg_gpa = round(sum(gpas) / len(gpas), 2)

        self.result = {
            "analysis": "GPA Statistics",
            "total_students": len(self.students),
            "average_gpa": avg_gpa,
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": high_performers_count
        }
        return self.result

    def run_advanced_tasks(self):

        print("\n" + "-" * 30)
        print("Lambda / Map / Filter Analysis")
        print("-" * 30)


        top_list = list(filter(lambda x: float(x['GPA']) > 3.8, self.students))
        print(f"GPA > 3.8 : {len(top_list)} students")


        gpa_values = list(map(lambda x: float(x['GPA']), self.students))
        print(f"GPA values (first 5) : {gpa_values[:5]}")


        hard_workers = list(filter(lambda x: float(x['study_hours_per_day']) > 4, self.students))
        print(f"Students studying > 4 hrs : {len(hard_workers)}")
        print("-" * 30)

    def print_results(self):
        if not self.result: return
        print("\nGPA Analysis Summary:")
        print(f"Total students : {self.result['total_students']}")
        print(f"Average GPA    : {self.result['average_gpa']}")
        print(f"Highest GPA    : {self.result['max_gpa']}")
        print(f"Lowest GPA     : {self.result['min_gpa']}")
        print(f"Students GPA>3.5 : {self.result['high_performers']}")

#Task 4
class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)
            print(f"\nResult saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving file: {e}")

#Task 5
def main():
    target_file = 'students.csv'


    fm = FileManager(target_file)
    if not fm.check_file():
        return
    fm.create_output_folder()


    dl = DataLoader(target_file)
    data = dl.load()
    if not data: return
    dl.preview(5)


    analyser = DataAnalyser(data)
    analyser.analyse()


    analyser.run_lambda_tasks = analyser.run_advanced_tasks()


    print("\n==============================")
    print("ANALYSIS RESULT")
    print("==============================")
    analyser.print_results()
    print("==============================")


    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()

if __name__ == "__main__":
    main()