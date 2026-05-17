import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
import re
import os


# ─────────────────────────────────────────────
# STEP 1: LOAD CSV WITH EXCEPTION HANDLING
# ─────────────────────────────────────────────

def load_csv(filepath):
    """
    Loads a CSV file into a Pandas DataFrame.
    Uses exception handling to catch missing files or bad formats.
    Topics: File Handling, Exception Handling
    """
    try:
        df = pd.read_csv(filepath)
        print(f"[✓] File loaded successfully: '{filepath}'")
        print(f"    Rows: {len(df)} | Columns: {list(df.columns)}")
        return df

    except FileNotFoundError:
        print(f"[✗] Error: File '{filepath}' not found.")
        return None

    except pd.errors.EmptyDataError:
        print(f"[✗] Error: The file '{filepath}' is empty.")
        return None

    except Exception as e:
        print(f"[✗] Unexpected error while loading file: {e}")
        return None

    finally:
        print("[i] load_csv() execution complete.\n")


# ─────────────────────────────────────────────
# STEP 2: VALIDATE EMAILS USING REGEX
# ─────────────────────────────────────────────

def validate_email(email):
    """
    Validates a single email address using Regular Expressions.
    Returns True if valid, False otherwise.
    Topics: Regular Expressions (Regex)
    """
    # Pattern: something@something.something
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
    return bool(re.match(pattern, str(email)))


def validate_all_emails(df):
    """
    Applies email validation to the entire DataFrame.
    Adds a new column 'Email_Valid' (True/False).
    Topics: Pandas, Lists, Dictionaries, Regex
    """
    print("─" * 50)
    print("  EMAIL VALIDATION REPORT")
    print("─" * 50)

    df['Email_Valid'] = df['Email'].apply(validate_email)

    # Loop through and report each student
    for _, row in df.iterrows():
        status = "✓ Valid  " if row['Email_Valid'] else "✗ INVALID"
        print(f"  [{status}] {row['Name']:<12} → {row['Email']}")

    valid_count   = df['Email_Valid'].sum()
    invalid_count = len(df) - valid_count
    print(f"\n  Total Valid: {valid_count} | Total Invalid: {invalid_count}")
    print("─" * 50 + "\n")

    return df


# ─────────────────────────────────────────────
# STEP 3: CLEAN DATA
# ─────────────────────────────────────────────

def clean_data(df):
    """
    Cleans the DataFrame:
      - Drops rows with missing values
      - Strips extra whitespace from string columns
      - Ensures numeric columns have correct types
      - Flags 'At Risk' students
    Topics: Pandas, Data Structures, Control Structures
    """
    print("─" * 50)
    print("  DATA CLEANING REPORT")
    print("─" * 50)

    original_count = len(df)

    # Drop rows with any missing values
    df = df.dropna()
    print(f"  [✓] Dropped rows with missing values: {original_count - len(df)} removed")

    # Strip whitespace from string columns
    string_cols = df.select_dtypes(include='object').columns
    for col in string_cols:
        df[col] = df[col].str.strip()
    print(f"  [✓] Stripped whitespace from: {list(string_cols)}")

    # Ensure correct numeric types
    numeric_cols = ['Hours_Studied', 'Previous_Score', 'Attendance_%', 'Final_Score']
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.dropna(subset=numeric_cols)
    print(f"  [✓] Numeric columns enforced: {numeric_cols}")

    # Flag 'At Risk' students: hours < 5 AND attendance < 50%
    df['At_Risk'] = (df['Hours_Studied'] < 5) & (df['Attendance_%'] < 50)
    at_risk_count = df['At_Risk'].sum()
    print(f"  [✓] At-Risk students flagged: {at_risk_count}")

    print(f"\n  Final clean rows: {len(df)}")
    print("─" * 50 + "\n")

    return df


# ─────────────────────────────────────────────
# STEP 4: SHOW SUMMARY STATISTICS
# ─────────────────────────────────────────────

def show_summary(df):
    """
    Displays summary statistics using NumPy and Pandas.
    Topics: Pandas, NumPy, Lists, Dictionaries
    """
    print("─" * 50)
    print("  DATASET SUMMARY")
    print("─" * 50)

    # Store stats in a dictionary (Python Data Structure)
    stats = {
        "Total Students"       : len(df),
        "Avg Hours Studied"    : round(np.mean(df['Hours_Studied']), 2),
        "Avg Attendance %"     : round(np.mean(df['Attendance_%']), 2),
        "Avg Previous Score"   : round(np.mean(df['Previous_Score']), 2),
        "Avg Final Score"      : round(np.mean(df['Final_Score']), 2),
        "At-Risk Students"     : int(df['At_Risk'].sum()),
        "Invalid Emails"       : int((~df['Email_Valid']).sum()),
    }

    for key, value in stats.items():
        print(f"  {key:<25} : {value}")

    print("─" * 50 + "\n")
    return stats


# ─────────────────────────────────────────────
# STEP 5: EXPORT CLEANED DATA TO JSON
# ─────────────────────────────────────────────

def export_to_json(df, output_path="cleaned_students.json"):
    """
    Exports the cleaned DataFrame to a JSON file.
    Topics: File Handling, Dictionaries
    """
    try:
        # Convert DataFrame to list of dictionaries
        records = df.to_dict(orient='records')

        with open(output_path, 'w') as f:
            json.dump(records, f, indent=4)

        print(f"[✓] Cleaned data exported to JSON: '{output_path}'\n")

    except Exception as e:
        print(f"[✗] Error exporting JSON: {e}")

    finally:
        print("[i] export_to_json() complete.\n")


# ─────────────────────────────────────────────
# STEP 6: CREATE SCATTER PLOT + REGRESSION LINE
# ─────────────────────────────────────────────

def plot_data(df, output_path="student_performance_plot.png"):
    """
    Creates a scatter plot of Hours Studied vs Final Score.
    Adds a basic regression line using NumPy polyfit.
    Color-codes At-Risk students in red.
    Topics: Matplotlib, NumPy, Data Visualization
    """
    try:
        fig, ax = plt.subplots(figsize=(10, 6))

        # Separate At-Risk and On-Track students using lists
        at_risk    = df[df['At_Risk'] == True]
        on_track   = df[df['At_Risk'] == False]

        # Scatter plot — On Track (blue) and At Risk (red)
        ax.scatter(on_track['Hours_Studied'], on_track['Final_Score'],
                   color='steelblue', label='On Track', s=80, zorder=3)
        ax.scatter(at_risk['Hours_Studied'], at_risk['Final_Score'],
                   color='tomato', label='At Risk', s=80, marker='X', zorder=3)

        # Annotate each student with their name
        for _, row in df.iterrows():
            ax.annotate(row['Name'],
                        (row['Hours_Studied'], row['Final_Score']),
                        textcoords="offset points", xytext=(6, 4),
                        fontsize=8, color='dimgray')

        # Regression line using NumPy polyfit (degree 1 = linear)
        x = df['Hours_Studied'].values
        y = df['Final_Score'].values
        m, b = np.polyfit(x, y, 1)
        x_line = np.linspace(x.min(), x.max(), 100)
        y_line = m * x_line + b
        ax.plot(x_line, y_line, color='darkorange', linewidth=2,
                linestyle='--', label=f'Regression Line\ny = {m:.2f}x + {b:.2f}')

        # Labels and styling
        ax.set_title('Student Performance: Hours Studied vs Final Score',
                     fontsize=14, fontweight='bold', pad=15)
        ax.set_xlabel('Hours Studied', fontsize=12)
        ax.set_ylabel('Final Score', fontsize=12)
        ax.legend(fontsize=10)
        ax.grid(True, linestyle='--', alpha=0.4)
        ax.set_facecolor('#f9f9f9')
        fig.patch.set_facecolor('white')

        plt.tight_layout()
        plt.savefig(output_path, dpi=150)
        plt.close()

        print(f"[✓] Plot saved as '{output_path}'\n")

    except Exception as e:
        print(f"[✗] Error creating plot: {e}")


# ─────────────────────────────────────────────
# MAIN — Run all steps in order
# ─────────────────────────────────────────────

def run_data_wrangler(csv_path="data/students.csv"):
    """
    Master function that runs all Data Wrangler steps.
    Call this from main.py to integrate with other modules.
    Returns the cleaned DataFrame for use by the AI Modeler.
    """
    print("\n" + "=" * 50)
    print("   DATA WRANGLER MODULE — Amna Kousar")
    print("=" * 50 + "\n")

    # Step 1 — Load CSV
    df = load_csv(csv_path)
    if df is None:
        return None

    # Step 2 — Validate emails
    df = validate_all_emails(df)

    # Step 3 — Clean data
    df = clean_data(df)

    # Step 4 — Show summary
    show_summary(df)

    # Step 5 — Export to JSON
    export_to_json(df, output_path="data/cleaned_students.json")

    # Step 6 — Create plot
    plot_data(df, output_path="outputs/student_performance_plot.png")

    print("=" * 50)
    print("   DATA WRANGLER MODULE COMPLETE ✓")
    print("=" * 50 + "\n")

    return df   # Hand off clean data to ai_model.py


# ─────────────────────────────────────────────
# Run directly for testing
# ─────────────────────────────────────────────
if __name__ == "__main__":
    cleaned_df = run_data_wrangler(csv_path="../data/students.csv")

    if cleaned_df is not None:
        print("Preview of cleaned data:")
        print(cleaned_df[['Name', 'Hours_Studied', 'Attendance_%',
                           'Final_Score', 'Email_Valid', 'At_Risk']].to_string(index=False))
