"""
Main Integration Script for Student Performance Tracker
Orchestrates all three modules: data_wrangler, ai_model, oop_models
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# Import modules
try:
    from data_wrangler import run_data_wrangler
    from ai_model import run_ai_model
    from oop_models import Student, Course, InvalidScoreError, InvalidAttendanceError
    print("[✓] All modules imported successfully\n")
except ImportError as e:
    print(f"[✗] Import Error: {e}")
    sys.exit(1)

try:
    from fpdf import FPDF
    HAS_FPDF = True
except ImportError:
    print("[!] Warning: FPDF not available. PDF generation will be skipped.\n")
    HAS_FPDF = False


def generate_pdf_report(df, output_path: str) -> bool:
    """
    Generate a simple PDF report using FPDF.
    
    Args:
        df: DataFrame with student data and predictions
        output_path: Path where PDF should be saved
        
    Returns:
        bool: True if successful
    """
    if not HAS_FPDF:
        return False
    
    try:
        # Ensure output directory exists
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=11)
        
        # Title
        pdf.set_font("Helvetica", "B", 16)
        pdf.cell(0, 10, "STUDENT PERFORMANCE REPORT", ln=True, align="C")
        
        # Timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pdf.set_font("Helvetica", size=9)
        pdf.cell(0, 6, f"Generated: {timestamp}", ln=True, align="R")
        pdf.ln(8)
        
        # Summary Stats
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 8, "SUMMARY STATISTICS", ln=True)
        
        pdf.set_font("Helvetica", size=10)
        total_students = len(df)
        avg_score = df['Final_Score'].mean()
        avg_predicted = df['Predicted_Score'].mean()
        avg_hours = df['Hours_Studied'].mean()
        avg_attend = df['Attendance_%'].mean()
        on_track = len(df[df['Status'] == 'On Track'])
        at_risk = len(df[df['Status'] == 'AT RISK'])
        
        stats_text = f"""Total Students: {total_students}
Average Final Score: {avg_score:.2f}
Average Predicted Score: {avg_predicted:.2f}
Average Study Hours: {avg_hours:.2f}
Average Attendance: {avg_attend:.2f}%
On-Track Students: {on_track}
At-Risk Students: {at_risk}"""
        
        pdf.multi_cell(0, 5, stats_text)
        pdf.ln(5)
        
        # At-Risk Students
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 8, "AT-RISK STUDENTS", ln=True)
        
        at_risk_df = df[df['Status'] == 'AT RISK']
        if len(at_risk_df) == 0:
            pdf.set_font("Helvetica", size=10)
            pdf.cell(0, 6, "No at-risk students detected.", ln=True)
        else:
            pdf.set_font("Helvetica", size=9)
            for idx, (_, student) in enumerate(at_risk_df.iterrows(), 1):
                name = str(student['Name'])[:20]
                hours = student['Hours_Studied']
                attend = student['Attendance_%']
                line = f"{idx}. {name}: Study={hours}h, Attend={attend}%"
                pdf.multi_cell(0, 5, line)
        
        pdf.ln(5)
        
        # Recommendations
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 8, "RECOMMENDATIONS", ln=True)
        
        pdf.set_font("Helvetica", size=9)
        recommendations = """1. Increase study hours: Low performers need 10+ hours weekly
2. Improve attendance: Target 75%+ attendance
3. Early intervention: Contact at-risk students within 1 week
4. Peer tutoring: Pair with high performers
5. Weekly monitoring: Track progress"""
        
        pdf.multi_cell(0, 5, recommendations)
        
        # Footer
        pdf.ln(5)
        pdf.set_font("Helvetica", "I", 8)
        pdf.cell(0, 10, "AI Tutor System - Student Performance Tracker", align="C")
        
        # Save PDF
        pdf.output(output_path)
        print(f"[✓] PDF report generated: {output_path}\n")
        return True
        
    except Exception as e:
        print(f"[!] Error generating PDF: {e}\n")
        return False


def main(csv_path: str = "../data/students.csv",
         json_output: str = "../data/cleaned_students.json",
         weights_path: str = "../data/weights.npy",
         plot_output: str = "../outputs/student_performance_plot.png",
         report_output: str = "../outputs/progress_report.pdf"):
    """
    Main integration pipeline - three stages.
    
    Args:
        csv_path: Input CSV file path
        json_output: Cleaned data JSON output
        weights_path: Model weights output
        plot_output: Visualization output
        report_output: PDF report output
    """
    
    print("=" * 70)
    print("  STUDENT PERFORMANCE & PROGRESSION TRACKER")
    print("  Integrated Pipeline")
    print("=" * 70 + "\n")
    
    # Stage 1: Data Wrangling
    print("[Stage 1/3] DATA WRANGLING")
    print("-" * 70)
    
    cleaned_df = run_data_wrangler(csv_path=csv_path)
    
    if cleaned_df is None:
        print("[✗] Data wrangling failed. Exiting.")
        return None, None
    
    # Stage 2: AI Modeling
    print("[Stage 2/3] AI MODELING")
    print("-" * 70)
    
    df_with_predictions = run_ai_model(
        cleaned_df,
        learning_rate=0.01,
        epochs=500,
        weights_path=weights_path
    )
    
    if df_with_predictions is None:
        print("[✗] AI modeling failed. Exiting.")
        return cleaned_df, None
    
    # Stage 3: OOP & Report Generation
    print("[Stage 3/3] OOP MODELS & REPORT GENERATION")
    print("-" * 70 + "\n")
    
    try:
        # Create course
        course = Course(
            course_id="AI-101",
            course_name="Programming Fundamentals of AI",
            instructor="Sir Shahrukh",
            credits=4
        )
        
        # Create student objects
        students_list = []
        for _, row in df_with_predictions.iterrows():
            try:
                student = Student(
                    student_id=f"ST_{int(row.name):03d}",
                    name=row['Name'],
                    email=row['Email'],
                    hours_studied=row['Hours_Studied'],
                    previous_score=row['Previous_Score'],
                    attendance=row['Attendance_%'],
                    final_score=row['Final_Score']
                )
                
                student.assign_grade()
                student.set_predictions(
                    predicted_score=row['Predicted_Score'],
                    predicted_grade=row['Predicted_Grade']
                )
                
                student.enroll_in_course(course)
                students_list.append(student)
                
            except (InvalidScoreError, InvalidAttendanceError) as e:
                print(f"[!] Skipped {row['Name']}: {e}")
                continue
        
        print(f"[✓] Created {len(students_list)} student objects")
        print(f"[✓] Course enrollment: {course.get_enrollment_stats()}\n")
        
        # Generate PDF report
        if HAS_FPDF:
            print("=" * 70)
            print("  GENERATING PDF REPORT")
            print("=" * 70 + "\n")
            
            generate_pdf_report(df_with_predictions, report_output)
        else:
            print("[!] FPDF not available - skipping PDF generation\n")
        
        # Final summary
        print("=" * 70)
        print("  PIPELINE COMPLETE")
        print("=" * 70)
        print("\nDELIVERABLES:")
        print(f"  ✓ Cleaned Data    -> {json_output}")
        print(f"  ✓ Model Weights   -> {weights_path}")
        print(f"  ✓ Visualization   -> {plot_output}")
        if HAS_FPDF:
            print(f"  ✓ PDF Report      -> {report_output}")
        print()
        
        return cleaned_df, df_with_predictions
        
    except Exception as e:
        print(f"[✗] Error: {e}")
        import traceback
        traceback.print_exc()
        return cleaned_df, None


if __name__ == "__main__":
    try:
        cleaned_data, predicted_data = main(
            csv_path="data/students.csv",
            json_output="data/cleaned_students.json",
            weights_path="data/weights.npy",
            plot_output="outputs/student_performance_plot.png",
            report_output="outputs/progress_report.pdf"
        )
        
        if predicted_data is not None:
            print("\nFINAL RESULTS:")
            print("-" * 70)
            cols = ['Name', 'Hours_Studied', 'Final_Score', 'Predicted_Score', 'Status']
            print(predicted_data[cols].to_string(index=False))
            print("-" * 70)
            
    except KeyboardInterrupt:
        print("\n[!] Pipeline interrupted by user.")
    except Exception as e:
        print(f"\n[✗] Error: {e}")
        import traceback
        traceback.print_exc()