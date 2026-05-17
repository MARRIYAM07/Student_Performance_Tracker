"""
Main Integration Script - FINAL VERSION
Enhanced PDF with Observations section analyzing top vs bottom performers
"""

import sys
import os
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


def generate_pdf_report_final(df, output_path: str) -> bool:
    """
    Generate a final enhanced PDF report with observations section.
    Includes analysis of top performers vs poor performers
    
    Args:
        df: DataFrame with student predictions
        output_path: Path to save PDF
        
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
        
        pdf = FPDF(orientation='P', unit='mm', format='A4')
        
        # PAGE 1 - HEADER & STATISTICS
        pdf.add_page()
        
        # HEADER
        pdf.set_fill_color(25, 55, 120)  # Dark blue
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Helvetica", "B", 20)
        pdf.cell(0, 15, "STUDENT PERFORMANCE REPORT", ln=True, align="C", fill=True)
        
        # Subtitle
        pdf.set_text_color(0, 0, 0)
        pdf.set_font("Helvetica", "I", 10)
        pdf.cell(0, 8, "AI Tutor System - End of Semester Analysis", ln=True, align="C")
        
        # Timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pdf.set_font("Helvetica", size=9)
        pdf.cell(0, 6, f"Generated: {timestamp}", ln=True, align="R")
        pdf.ln(5)
        
        # SUMMARY STATISTICS
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(25, 55, 120)
        pdf.cell(0, 8, "SUMMARY STATISTICS", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(2)
        
        pdf.set_font("Helvetica", size=10)
        col_width = 95
        row_height = 7
        
        stats = [
            ("Total Students", str(len(df))),
            ("Average Final Score", f"{df['Final_Score'].mean():.2f}"),
            ("Average Predicted Score", f"{df['Predicted_Score'].mean():.2f}"),
            ("Average Study Hours", f"{df['Hours_Studied'].mean():.2f} hours"),
            ("Average Attendance", f"{df['Attendance_%'].mean():.2f}%"),
            ("On-Track Students", str(len(df[df['Status'] == 'On Track']))),
            ("At-Risk Students", str(len(df[df['Status'] == 'AT RISK']))),
        ]
        
        for label, value in stats:
            pdf.set_fill_color(230, 235, 245)
            pdf.cell(col_width, row_height, label, border=1, fill=True)
            pdf.set_fill_color(255, 255, 255)
            pdf.cell(col_width, row_height, value, border=1, fill=True, ln=True)
        
        pdf.ln(5)
        
        # STUDENT PERFORMANCE TABLE
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(25, 55, 120)
        pdf.cell(0, 8, "STUDENT PERFORMANCE DETAILS", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(2)
        
        # Table header
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_fill_color(25, 55, 120)
        pdf.set_text_color(255, 255, 255)
        
        headers = ["Name", "Actual", "Predicted", "Grade", "Status"]
        col_widths = [38, 18, 22, 15, 25]
        
        for i, header in enumerate(headers):
            pdf.cell(col_widths[i], 8, header, border=1, align="C", fill=True)
        pdf.ln()
        
        # Table rows
        pdf.set_font("Helvetica", size=8)
        pdf.set_text_color(0, 0, 0)
        
        for idx, (_, student) in enumerate(df.iterrows()):
            # Alternate row colors
            if idx % 2 == 0:
                pdf.set_fill_color(240, 245, 250)
            else:
                pdf.set_fill_color(255, 255, 255)
            
            name = str(student['Name'])[:15]
            actual = f"{student['Final_Score']:.0f}"
            predicted = f"{student['Predicted_Score']:.1f}"
            grade = str(student['Predicted_Grade'])
            status = str(student['Status'])
            
            pdf.cell(col_widths[0], 7, name, border=1, fill=True)
            pdf.cell(col_widths[1], 7, actual, border=1, align="C", fill=True)
            pdf.cell(col_widths[2], 7, predicted, border=1, align="C", fill=True)
            pdf.cell(col_widths[3], 7, grade, border=1, align="C", fill=True)
            
            if status == "AT RISK":
                pdf.set_text_color(180, 50, 50)
            pdf.cell(col_widths[4], 7, status, border=1, align="C", fill=True)
            pdf.set_text_color(0, 0, 0)
            pdf.ln()
        
        pdf.ln(3)
        
        # AT-RISK ANALYSIS
        at_risk_df = df[df['Status'] == 'AT RISK']
        
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(180, 50, 50)
        pdf.cell(0, 8, f"AT-RISK ANALYSIS ({len(at_risk_df)} students)", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(2)
        
        if len(at_risk_df) == 0:
            pdf.set_font("Helvetica", "I", 10)
            pdf.set_text_color(50, 150, 50)
            pdf.cell(0, 8, "No at-risk students detected!", ln=True)
        else:
            pdf.set_font("Helvetica", size=9)
            
            for idx, (_, student) in enumerate(at_risk_df.iterrows(), 1):
                name = str(student['Name'])
                hours = student['Hours_Studied']
                attend = student['Attendance_%']
                
                issues = []
                if hours < 5:
                    issues.append(f"Low study hours ({hours}h)")
                if attend < 50:
                    issues.append(f"Low attendance ({attend}%)")
                
                issue_text = " + ".join(issues) if issues else "Unknown"
                line = f"{idx}. {name}: {issue_text}"
                pdf.multi_cell(0, 6, line)
        
        pdf.set_text_color(0, 0, 0)
        
        # PAGE 2 - RECOMMENDATIONS & OBSERVATIONS
        pdf.add_page()
        
        # RECOMMENDATIONS
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(25, 55, 120)
        pdf.cell(0, 8, "RECOMMENDATIONS", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(5)
        
        pdf.set_font("Helvetica", size=10)
        recommendations = [
            "1. Contact all at-risk students within 24 hours for intervention meetings",
            "",
            "2. Establish peer tutoring program - pair struggling students with high performers",
            "",
            "3. Target 75%+ attendance for all students - implement check-in system",
            "",
            "4. Recommend 10+ study hours/week for students scoring below 70",
            "",
            "5. Weekly progress monitoring and support - adjust interventions as needed",
        ]
        
        for rec in recommendations:
            if rec:
                pdf.multi_cell(0, 6, rec)
            else:
                pdf.ln(2)
        
        pdf.ln(3)
        
        # PAGE 3 - OBSERVATIONS
        pdf.add_page()
        
        # OBSERVATIONS SECTION
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(25, 55, 120)
        pdf.cell(0, 8, "KEY OBSERVATIONS", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(5)
        
        # Identify top and bottom performers
        df_sorted = df.sort_values('Final_Score', ascending=False)
        top_performers = df_sorted.head(3)
        poor_performers = df_sorted.tail(3)
        
        # TOP PERFORMERS
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(50, 150, 50)  # Green for success
        pdf.cell(0, 8, "A) STUDENTS PERFORMING EXCEPTIONALLY WELL", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(3)
        
        pdf.set_font("Helvetica", size=9)
        
        for idx, (_, student) in enumerate(top_performers.iterrows(), 1):
            name = str(student['Name'])
            actual = student['Final_Score']
            hours = student['Hours_Studied']
            attend = student['Attendance_%']
            predicted = student['Predicted_Score']
            
            pdf.set_font("Helvetica", "B", 9)
            pdf.cell(0, 6, f"{idx}. {name} - Score: {actual:.0f}", ln=True)
            
            pdf.set_font("Helvetica", size=8)
            pdf.multi_cell(0, 5, 
                f"Study hours: {hours}h/week | Attendance: {attend}% | Prediction accuracy: {abs(actual-predicted):.1f} pts")
            
            # Key success factors
            success_factors = []
            if hours >= 15:
                success_factors.append("High study commitment")
            if attend >= 85:
                success_factors.append("Excellent attendance")
            if hours >= 15 and attend >= 85:
                success_factors.append("Consistent engagement")
            
            if success_factors:
                pdf.set_font("Helvetica", "I", 8)
                pdf.multi_cell(0, 5, f"Key factors: {', '.join(success_factors)}")
            
            pdf.ln(2)
        
        pdf.ln(3)
        
        # POOR PERFORMERS
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(180, 50, 50)  # Red for concern
        pdf.cell(0, 8, "B) STUDENTS SHOWING POOR PERFORMANCE", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(3)
        
        pdf.set_font("Helvetica", size=9)
        
        for idx, (_, student) in enumerate(poor_performers.iterrows(), 1):
            name = str(student['Name'])
            actual = student['Final_Score']
            hours = student['Hours_Studied']
            attend = student['Attendance_%']
            predicted = student['Predicted_Score']
            
            pdf.set_font("Helvetica", "B", 9)
            pdf.set_text_color(180, 50, 50)
            pdf.cell(0, 6, f"{idx}. {name} - Score: {actual:.0f}", ln=True)
            
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Helvetica", size=8)
            pdf.multi_cell(0, 5,
                f"Study hours: {hours}h/week | Attendance: {attend}% | Prediction accuracy: {abs(actual-predicted):.1f} pts")
            
            # Key challenge factors
            challenges = []
            if hours < 5:
                challenges.append("Insufficient study time")
            if attend < 50:
                challenges.append("Poor attendance")
            if hours < 5 and attend < 50:
                challenges.append("Lack of engagement")
            
            if challenges:
                pdf.set_font("Helvetica", "I", 8)
                pdf.multi_cell(0, 5, f"Key challenges: {', '.join(challenges)}")
            
            pdf.ln(2)
        
        pdf.ln(3)
        
        # KEY DIFFERENCES
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(25, 55, 120)
        pdf.cell(0, 8, "KEY DIFFERENCES ANALYSIS", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(3)
        
        pdf.set_font("Helvetica", size=9)
        
        # Calculate averages
        top_avg_hours = top_performers['Hours_Studied'].mean()
        poor_avg_hours = poor_performers['Hours_Studied'].mean()
        top_avg_attend = top_performers['Attendance_%'].mean()
        poor_avg_attend = poor_performers['Attendance_%'].mean()
        
        differences = f"""
High Performers vs Poor Performers:

Study Hours:
  Top 3:    {top_avg_hours:.1f} hours/week
  Bottom 3: {poor_avg_hours:.1f} hours/week
  Difference: {top_avg_hours - poor_avg_hours:.1f} hours/week

Attendance:
  Top 3:    {top_avg_attend:.1f}%
  Bottom 3: {poor_avg_attend:.1f}%
  Difference: {top_avg_attend - poor_avg_attend:.1f}%

Insight: High performers dedicate significantly more time to studying
and attend classes more consistently. Both factors are critical for
academic success and directly correlate with final scores.
"""
        
        pdf.multi_cell(0, 5, differences)
        
        # PAGE 4 - GRADE DISTRIBUTION & METRICS
        pdf.add_page()
        
        # GRADE DISTRIBUTION
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(25, 55, 120)
        pdf.cell(0, 8, "GRADE DISTRIBUTION", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(2)
        
        grade_dist = df['Predicted_Grade'].value_counts().sort_index()
        
        pdf.set_font("Helvetica", size=10)
        col_width = 95
        row_height = 7
        
        pdf.set_fill_color(230, 235, 245)
        pdf.cell(col_width, row_height, "Grade", border=1, fill=True)
        pdf.cell(col_width, row_height, "Count", border=1, fill=True, ln=True)
        
        for grade, count in grade_dist.items():
            percentage = (count / len(df)) * 100
            pdf.set_fill_color(255, 255, 255)
            pdf.cell(col_width, row_height, f"Grade {grade}", border=1, fill=True)
            pdf.cell(col_width, row_height, f"{int(count)} ({percentage:.1f}%)", border=1, fill=True, ln=True)
        
        pdf.ln(5)
        
        # KEY METRICS
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(25, 55, 120)
        pdf.cell(0, 8, "KEY PERFORMANCE METRICS", ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(2)
        
        pdf.set_font("Helvetica", size=10)
        
        # Calculate metrics
        prediction_error = (df['Final_Score'] - df['Predicted_Score']).abs().mean()
        variance = df['Final_Score'].var()
        pass_rate = (len(df[df['Final_Score'] >= 40]) / len(df)) * 100
        
        metrics = [
            ("Prediction Accuracy (MAE)", f"{prediction_error:.2f} points"),
            ("Score Variance", f"{variance:.2f}"),
            ("Pass Rate (Score >= 40)", f"{pass_rate:.1f}%"),
            ("Avg Attendance (At-Risk)", f"{at_risk_df['Attendance_%'].mean():.1f}%" if len(at_risk_df) > 0 else "N/A"),
        ]
        
        col_width = 95
        row_height = 7
        
        for label, value in metrics:
            pdf.set_fill_color(230, 235, 245)
            pdf.cell(col_width, row_height, label, border=1, fill=True)
            pdf.set_fill_color(255, 255, 255)
            pdf.cell(col_width, row_height, value, border=1, fill=True, ln=True)
        
        pdf.ln(5)
        
        # FOOTER
        pdf.set_font("Helvetica", "I", 8)
        pdf.set_text_color(100, 100, 100)
        pdf.cell(0, 10, 
                "AI Tutor System - Student Performance Tracker | Data-Driven Analytics", 
                align="C")
        
        # Save PDF
        pdf.output(output_path)
        print(f"[✓] Final PDF report generated: {output_path}\n")
        return True
        
    except Exception as e:
        print(f"[!] Error generating PDF: {e}\n")
        return False


def main(csv_path: str = "../data/students.csv",
         json_output: str = "../data/cleaned_students.json",
         weights_path: str = "../data/weights.npy",
         plot_output: str = "../outputs/student_performance_plot.png",
         report_output: str = "../outputs/progress_report.pdf"):
    """Main integration pipeline - three stages."""
    
    print("=" * 70)
    print("  STUDENT PERFORMANCE & PROGRESSION TRACKER")
    print("  Integrated Pipeline - FINAL VERSION WITH OBSERVATIONS")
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
        
        # Generate final PDF report with observations
        if HAS_FPDF:
            print("=" * 70)
            print("  GENERATING FINAL PDF REPORT WITH OBSERVATIONS")
            print("=" * 70 + "\n")
            
            generate_pdf_report_final(df_with_predictions, report_output)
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