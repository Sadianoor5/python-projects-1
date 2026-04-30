import pandas as pd
class Student:
    def __init__(self, Name, Math_Score, Science_Score):
        self.Name = Name
        self.Math_Score = Math_Score
        self.Science_Score = Science_Score
        self.status = ""
    def check_status(self):
        avg = (self.Math_Score + self.Science_Score) / 2
        if avg >= 50:
            self.status = "Pass"
        else:
            self.status = "fail"
df = pd.read_csv("raw_grade.csv")
df = df.fillna(0)
Students_data = []
for _, row in df.iterrows():
    s = Student(row["Student_Name"], row["Math_Score"], row["Science_Score"])
    s.check_status()
    Students_data.append({
        "Student_Name": s.Name,
        "Math_Score": s.Math_Score,
        "Science_Score": s.Science_Score,
        "Status": s.status
    })
final_df = pd.DataFrame(Students_data)
final_df["School_Year"] = "2023-2024"
final_df.to_csv("final_grades.csv", index=False)