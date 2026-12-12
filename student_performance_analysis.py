
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Student Performance Data Analysis
# Dataset contains fictional sample student records.

data = {
    'Student_ID': range(1, 16),
    'Name': [
        'Aarav', 'Priya', 'Rahul', 'Sneha', 'Aditya',
        'Neha', 'Rohan', 'Ananya', 'Karan', 'Isha',
        'Vikram', 'Pooja', 'Arjun', 'Meera', 'Sahil'
    ],
    'Maths': [85, 72, 90, 65, 78, 88, 56, 92, 70, 81, 60, 75, 95, 68, 84],
    'Science': [88, 75, 92, 70, 80, 85, 60, 95, 72, 83, 65, 78, 93, 71, 86],
    'English': [80, 78, 85, 68, 75, 90, 62, 88, 74, 79, 66, 82, 91, 73, 84],
    'Attendance': [95, 88, 98, 75, 82, 92, 70, 96, 85, 90, 72, 87, 99, 80, 94]
}

df = pd.DataFrame(data)

# Introduce missing values for cleaning practice
df.loc[3, 'Maths'] = np.nan
df.loc[7, 'Science'] = np.nan
df.loc[10, 'Attendance'] = np.nan

# Data inspection
print("DATASET INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Handle missing values using column averages
for column in ['Maths', 'Science', 'English', 'Attendance']:
    df[column] = df[column].fillna(df[column].mean())

# Calculate average marks
df['Average_Marks'] = df[
    ['Maths', 'Science', 'English']
].mean(axis=1)

# Assign grades
def calculate_grade(avg):
    if avg >= 90:
        return 'A+'
    elif avg >= 80:
        return 'A'
    elif avg >= 70:
        return 'B'
    elif avg >= 60:
        return 'C'
    else:
        return 'D'

df['Grade'] = df['Average_Marks'].apply(calculate_grade)

# Display student results
print("\nSTUDENT PERFORMANCE")
print(df[['Student_ID', 'Name', 'Average_Marks', 'Grade']])

print("\nOVERALL CLASS AVERAGE:",
      round(df['Average_Marks'].mean(), 2))

# Identify highest and lowest performers
top_student = df.loc[df['Average_Marks'].idxmax()]
low_student = df.loc[df['Average_Marks'].idxmin()]

print("\nHIGHEST PERFORMER:", top_student['Name'])
print("HIGHEST AVERAGE:", round(top_student['Average_Marks'], 2))

print("\nLOWEST PERFORMER:", low_student['Name'])
print("LOWEST AVERAGE:", round(low_student['Average_Marks'], 2))

# Subject-wise average
print("\nSUBJECT-WISE AVERAGES")
print(df[['Maths', 'Science', 'English']].mean().round(2))

# Grade distribution chart
grade_counts = df['Grade'].value_counts()

plt.figure(figsize=(7, 5))
plt.bar(grade_counts.index, grade_counts.values)
plt.title('Grade Distribution')
plt.xlabel('Grade')
plt.ylabel('Number of Students')
plt.tight_layout()
plt.savefig('grade_distribution.png')
plt.show()

# Average marks chart
plt.figure(figsize=(10, 5))
plt.bar(df['Name'], df['Average_Marks'])
plt.title('Average Marks of Students')
plt.xlabel('Student Name')
plt.ylabel('Average Marks')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('average_marks.png')
plt.show()

# Subject-wise performance chart
subject_averages = df[
    ['Maths', 'Science', 'English']
].mean()

plt.figure(figsize=(7, 5))
plt.bar(subject_averages.index, subject_averages.values)
plt.title('Subject-wise Average Marks')
plt.xlabel('Subject')
plt.ylabel('Average Marks')
plt.tight_layout()
plt.savefig('subject_averages.png')
plt.show()

# Save cleaned dataset
df.to_csv('cleaned_student_performance.csv', index=False)

print("\nAnalysis completed successfully!")
print("Cleaned dataset saved successfully.")

