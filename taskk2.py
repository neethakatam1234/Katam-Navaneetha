import pandas as pd
from fpdf import FPDF
df = pd.read_csv("data.csv")
total_students = len(df)
average_score = df["Score"].mean()
max_score = df["Score"].max()
min_score = df["Score"].min()
department_counts = df["Department"].value_counts()
class PDFReport(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Student Score Report", ln=True, align="C")

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

    def add_summary(self):
        self.set_font("Arial", "", 12)
        self.ln(10)
        self.cell(0, 10, f"Total Students: {total_students}", ln=True)
        self.cell(0, 10, f"Average Score: {average_score:.2f}", ln=True)
        self.cell(0, 10, f"Highest Score: {max_score}", ln=True)
        self.cell(0, 10, f"Lowest Score: {min_score}", ln=True)
        self.ln(10)
        self.cell(0, 10, "Department Distribution:", ln=True)
        for dept, count in department_counts.items():
            self.cell(0, 10, f" - {dept}: {count} students", ln=True)

    def add_table(self):
        self.set_font("Arial", "B", 12)
        self.ln(10)
        self.cell(40, 10, "Name", 1)
        self.cell(50, 10, "Department", 1)
        self.cell(30, 10, "Score", 1)
        self.ln()

        self.set_font("Arial", "", 12)
        for index, row in df.iterrows():
            self.cell(40, 10, row["Name"], 1)
            self.cell(50, 10, row["Department"], 1)
            self.cell(30, 10, str(row["Score"]), 1)
            self.ln()
pdf = PDFReport()
pdf.add_page()
pdf.add_summary()
pdf.add_table()
pdf.output("output_report.pdf")
print("PDF report generated as 'output_report.pdf'")
