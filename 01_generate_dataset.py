"""
Student Performance Dataset Generator
This script generates a realistic student performance dataset with 150 records
and saves it as a CSV file for EDA analysis.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

def generate_student_data(n_records=150):
    """
    Generate synthetic student performance data.
    
    Parameters:
    n_records (int): Number of student records to generate
    
    Returns:
    pd.DataFrame: Student performance dataset
    """
    
    # Generate basic student information
    student_ids = np.arange(1001, 1001 + n_records)
    names = [f"Student_{i}" for i in range(1, n_records + 1)]
    
    # Departments
    departments = np.random.choice(['Engineering', 'Science', 'Commerce', 'Arts', 'Medicine'], n_records)
    
    # Age (18-25 years)
    age = np.random.randint(18, 26, n_records)
    
    # Attendance percentage (60-100%)
    attendance = np.random.uniform(60, 100, n_records)
    
    # Study hours per week (5-50 hours)
    study_hours = np.random.uniform(5, 50, n_records)
    
    # Previous year GPA (2.0-4.0)
    prev_gpa = np.random.uniform(2.0, 4.0, n_records)
    
    # Midterm marks (30-100)
    midterm_marks = np.random.normal(loc=65, scale=15, size=n_records)
    midterm_marks = np.clip(midterm_marks, 30, 100)
    
    # Assignment scores (20-100)
    assignment_score = np.random.normal(loc=70, scale=12, size=n_records)
    assignment_score = np.clip(assignment_score, 20, 100)
    
    # Final exam marks (25-100)
    final_exam = np.random.normal(loc=68, scale=18, size=n_records)
    final_exam = np.clip(final_exam, 25, 100)
    
    # Project score (0-100) - some students may not have submitted
    project_score = np.where(
        np.random.rand(n_records) > 0.1,  # 90% submitted
        np.random.uniform(40, 100, n_records),
        np.nan  # 10% missing (not submitted)
    )
    
    # Number of classes attended
    classes_attended = np.clip(
        (attendance / 100 * 45).astype(int),  # Total 45 classes
        0,
        45
    )
    
    # Extra-curricular activities (0-5 activities)
    extracurricular = np.random.randint(0, 6, n_records)
    
    # Tutorial attendance (0-12 sessions)
    tutorial_attendance = np.random.randint(0, 13, n_records)
    
    # Internet speed at home (Mbps)
    internet_speed = np.random.normal(loc=50, scale=20, size=n_records)
    internet_speed = np.clip(internet_speed, 5, 100)
    
    # Sleep hours per night
    sleep_hours = np.random.normal(loc=6.5, scale=1.5, size=n_records)
    sleep_hours = np.clip(sleep_hours, 4, 10)
    
    # Scholarship status (0=No, 1=Yes)
    scholarship = np.random.choice([0, 1], n_records, p=[0.7, 0.3])
    
    # Previous exam passed (0=No, 1=Yes)
    previous_exam_passed = np.random.choice([0, 1], n_records, p=[0.15, 0.85])
    
    # Parental support (1=Low, 2=Medium, 3=High)
    parental_support = np.random.choice([1, 2, 3], n_records)
    
    # Create DataFrame
    df = pd.DataFrame({
        'Student_ID': student_ids,
        'Name': names,
        'Department': departments,
        'Age': age,
        'Attendance_%': np.round(attendance, 2),
        'Study_Hours_Per_Week': np.round(study_hours, 2),
        'Previous_Year_GPA': np.round(prev_gpa, 2),
        'Midterm_Marks': np.round(midterm_marks, 2),
        'Assignment_Score': np.round(assignment_score, 2),
        'Final_Exam_Marks': np.round(final_exam, 2),
        'Project_Score': np.round(project_score, 2),
        'Classes_Attended': classes_attended,
        'Extracurricular_Activities': extracurricular,
        'Tutorial_Attendance': tutorial_attendance,
        'Internet_Speed_Mbps': np.round(internet_speed, 2),
        'Sleep_Hours': np.round(sleep_hours, 2),
        'Scholarship_Status': scholarship,
        'Previous_Exam_Passed': previous_exam_passed,
        'Parental_Support_Level': parental_support
    })
    
    # Add some duplicates (2-3 duplicate rows) for demonstration
    if len(df) > 10:
        duplicate_indices = np.random.choice(df.index, size=2, replace=False)
        df = pd.concat([df, df.iloc[duplicate_indices]], ignore_index=True)
    
    # Calculate overall performance score (Final Grade)
    df['Final_Grade'] = (
        (df['Midterm_Marks'] * 0.25) +
        (df['Assignment_Score'] * 0.20) +
        (df['Final_Exam_Marks'] * 0.40) +
        (df['Project_Score'].fillna(0) * 0.15)
    )
    df['Final_Grade'] = np.round(df['Final_Grade'], 2)
    
    return df

def main():
    """Main function to generate and save the dataset."""
    print("=" * 70)
    print("STUDENT PERFORMANCE DATASET GENERATOR")
    print("=" * 70)
    
    # Generate dataset
    print("\n[1/3] Generating student performance data...")
    df = generate_student_data(n_records=150)
    
    # Display dataset info
    print(f"\n✓ Dataset generated successfully!")
    print(f"  Total records: {len(df)}")
    print(f"  Total columns: {len(df.columns)}")
    
    # Save to CSV
    print("\n[2/3] Saving dataset to CSV...")
    csv_path = r'data/student_data.csv'
    df.to_csv(csv_path, index=False)
    print(f"✓ Dataset saved to: {csv_path}")
    
    # Display preview
    print("\n[3/3] Dataset Preview:")
    print("-" * 70)
    print(df.head(10).to_string())
    print("\n" + "-" * 70)
    print(f"\nDataset Summary:")
    print(f"  Shape: {df.shape}")
    print(f"  Memory usage: {df.memory_usage(deep=True).sum() / 1024:.2f} KB")
    print(f"  Columns: {', '.join(df.columns.tolist())}")
    print("\n" + "=" * 70)
    print("Dataset generation completed successfully!")
    print("=" * 70)

if __name__ == "__main__":
    main()
