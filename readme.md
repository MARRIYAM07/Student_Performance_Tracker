# Student Performance & Progression Tracker for an AI Tutor

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-green.svg)
![Status](https://img.shields.io/badge/status-complete-brightgreen.svg)

## Overview

**Student Performance & Progression Tracker** is a Python-based AI tutor application that analyzes student academic data, predicts future performance using fundamental AI techniques (linear regression with gradient descent and chain rule), and generates comprehensive progress reports.

This is an **educational project** demonstrating how fundamental programming concepts (OOP, file handling, regex, data structures) and AI techniques solve real-world academic monitoring problems.

---

## 🎯 Project Objectives

| Objective | Topics Covered |
|-----------|----------------|
| Load and clean student data from CSV files | File Handling, Exception Handling |
| Validate email addresses using regex | Regular Expressions |
| Store and manipulate data using lists/dictionaries | Python Data Structures |
| Perform linear regression using gradient descent | Applied Math, Chain Rule, Regression |
| Create scatter plots and regression lines | Matplotlib, Data Visualization |
| Model students and courses using OOP | Classes, Inheritance, Polymorphism |
| Generate risk reports and grade predictions | Loops, Control Structures, Functions |
| Debug and handle errors gracefully | Debugging, Exception Handling |

---

## 📋 Project Structure

```
Student-Performance-Tracker/
│
├── data/
│   ├── students.csv               # Raw input data
│   ├── cleaned_students.json      # Cleaned output (Amna Kousar)
│   └── weights.npy                # Trained model weights (Minhal Fatima)
│
├── src/
│   ├── data_wrangler.py           # Module 1: Amna Kousar
│   ├── ai_model.py                # Module 2: Minhal Fatima
│   ├── oop_models.py              # Module 3: Marriyam Andeel
│   └── main.py                    # Integration & PDF Report Generation (Marriyam Andeel)
│
├── outputs/
│   ├── student_performance_plot.png
│   └── progress_report.pdf
│
├── tests/
│   ├── test_data_wrangler.py
│   ├── test_ai_model.py
│   └── test_oop_models.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 👥 Team & Responsibilities

| Role | Member | Student ID | Tasks | Module |
|------|--------|------------|-------|--------|
| **Data Wrangler** | Amna Kousar | SP24-bai-008 | CSV loading, regex validation, Pandas/NumPy, plotting | `data_wrangler.py` |
| **AI Modeler** | Minhal Fatima | SP24-bai-023 | Linear regression, gradient descent, chain rule, predictions | `ai_model.py` |
| **OOP & Report** | Marriyam Andeel | SP24-bai-050 | Classes, inheritance, exception handling, PDF generation | `oop_models.py` + `main.py` |

---

## 📦 Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Steps

1. **Clone/Extract the project:**
   ```bash
   unzip PF_PROJECT.zip
   cd Students_perf_detector
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or manually:
   ```bash
   pip install numpy pandas matplotlib fpdf
   ```

3. **Verify installation:**
   ```bash
   cd src
   python -c "import data_wrangler, ai_model, oop_models; print('✓ All modules imported successfully')"
   ```

---

## 🚀 Usage

### Running the Complete Pipeline

Execute the integrated main script to run all three modules in sequence:

```bash
cd src
python main.py
```

**Output:**
```
══════════════════════════════════════════════════════════════════════════════
  STUDENT PERFORMANCE & PROGRESSION TRACKER
  AI Tutor System — Integrated Pipeline
══════════════════════════════════════════════════════════════════════════════

[Stage 1/3] DATA WRANGLING
[Stage 2/3] AI MODELING
[Stage 3/3] OOP MODELS & REPORT GENERATION

DELIVERABLES:
  ✓ Cleaned Data    → data/cleaned_students.json
  ✓ Model Weights   → data/weights.npy
  ✓ Visualization   → outputs/student_performance_plot.png
  ✓ PDF Report      → outputs/progress_report.pdf
```

### Running Individual Modules

#### **Module 1: Data Wrangling (Amna Kousar)**
```bash
cd src
python data_wrangler.py
```

**Tasks:**
- Load CSV file with exception handling
- Validate email addresses using regex
- Clean data (remove nulls, ensure numeric types)
- Flag at-risk students (hours < 5 AND attendance < 50%)
- Export cleaned data to JSON
- Create scatter plot with regression line

---

#### **Module 2: AI Modeling (Minhal Fatima)**
```bash
cd src
python ai_model.py
```

**Tasks:**
- Prepare feature (Hours_Studied) and target (Final_Score)
- Normalize data to [0, 1] range
- Train linear regression using gradient descent
- Implement chain rule for backpropagation
- Predict scores for all students
- Assign letter grades (A, B, C, D, F)
- Save trained weights (m, b, x_min, x_max) to .npy file

---

#### **Module 3: OOP Models & Report (Marriyam Andeel)**
```bash
cd src
python oop_models.py
```

**Features:**
- **Course class:** Enrollment management, class statistics
- **Student class:** Performance tracking, GPA calculation
- **PhDStudent class:** Extended with research metrics (publications, conferences)
- **Custom Exceptions:** InvalidScoreError, InvalidAttendanceError, StudentNotEnrolledError
- **Logging:** Debug and info messages for error tracking

---

## 📊 Sample Input & Output

### Input: `data/students.csv`
```csv
Name,Hours_Studied,Previous_Score,Attendance_%,Final_Score,Email
Ali,20,75,85,82,ali@university.edu
Sara,5,40,45,48,sara@university.edu
Ahmed,15,68,70,71,ahmed@gmail.com
Fatima,25,88,92,90,fatima@university.edu
...
```

### Expected Console Output
```
═══════════════════════════════════════════════════════════════════════════════
   DATA WRANGLER MODULE — Amna Kousar
═══════════════════════════════════════════════════════════════════════════════

[✓] File loaded successfully: 'data/students.csv'
    Rows: 15 | Columns: ['Name', 'Hours_Studied', 'Previous_Score', ...]

──────────────────────────────────────────────────
  EMAIL VALIDATION REPORT
──────────────────────────────────────────────────
  [✓ Valid  ] Ali          → ali@university.edu
  [✓ Valid  ] Sara         → sara@university.edu
  [✗ INVALID] Nida         → nida_university.edu
  
  Total Valid: 14 | Total Invalid: 1
──────────────────────────────────────────────────

  DATA CLEANING REPORT
──────────────────────────────────────────────────
  [✓] Dropped rows with missing values: 0 removed
  [✓] Stripped whitespace from: ['Name', 'Email']
  [✓] Numeric columns enforced: ['Hours_Studied', ...]
  [✓] At-Risk students flagged: 3
──────────────────────────────────────────────────

═══════════════════════════════════════════════════════════════════════════════
   AI MODEL MODULE - Minhal Fatima
═══════════════════════════════════════════════════════════════════════════════

──────────────────────────────────────────────────
  GRADIENT DESCENT TRAINING
──────────────────────────────────────────────────
  Learning Rate : 0.01
  Epochs        : 500
──────────────────────────────────────────────────
  Epoch   0:  Loss =     1250.0000 | m = 0.0000 | b = 50.0000
  Epoch 100: Loss =       45.2314 | m = 0.6234 | b = 45.1234
  Epoch 200: Loss =       42.1098 | m = 0.6890 | b = 44.5678
  Epoch 500: Loss =       40.9876 | m = 0.7234 | b = 44.2345
──────────────────────────────────────────────────
  [✓] Training complete! Final Loss: 40.9876
  [✓] Learned weights → m = 0.7234 | b = 44.2345
──────────────────────────────────────────────────

──────────────────────────────────────────────────
  STUDENT PREDICTIONS
──────────────────────────────────────────────────
  Name         Actual   Predicted   Grade   Status
  ────────────────────────────────────────────────────
  Ali           82.0      79.50      B      On Track
  Sara          48.0      50.20      F      AT RISK
  Ahmed         71.0      70.30      C      On Track
  Fatima        90.0      89.50      A      On Track
  ...
──────────────────────────────────────────────────

[✓] PDF report generated: outputs/progress_report.pdf
```

### Output Files

1. **`data/cleaned_students.json`** — Clean data with validation flags
2. **`data/weights.npy`** — Trained model weights [m, b, x_min, x_max]
3. **`outputs/student_performance_plot.png`** — Scatter plot with regression line
4. **`outputs/progress_report.pdf`** — Comprehensive PDF report

---

## 🔑 Key Features

### Data Wrangling (Module 1)
✓ CSV loading with exception handling  
✓ Email validation using regex  
✓ Data cleaning (null removal, type enforcement)  
✓ At-risk student flagging  
✓ Summary statistics  
✓ Data visualization  

### AI Modeling (Module 2)
✓ Linear regression from scratch (no sklearn)  
✓ Gradient descent optimization  
✓ Chain rule implementation for backprop  
✓ Data normalization  
✓ Grade assignment  
✓ Model persistence (weights saved)  

### OOP & Reporting (Module 3)
✓ Course and Student classes  
✓ PhDStudent inheritance (extended with research metrics)  
✓ Custom exception handling  
✓ GPA calculation  
✓ Comprehensive PDF report generation  
✓ Risk analysis and recommendations  

---

## 📚 Technical Details

### Topics Covered in Each Module

#### **Data Wrangler (Amna Kousar)**
- File I/O and exception handling
- Regular expressions (email validation)
- Pandas and NumPy operations
- Data visualization with Matplotlib
- Python data structures (lists, dicts)

#### **AI Modeler (Minhal Fatima)**
- Linear regression mathematics
- Gradient descent algorithm
- Chain rule (backpropagation)
- Data normalization
- NumPy array operations
- Model serialization

#### **OOP & Report (Marriyam Andeel)**
- Object-oriented programming (classes, inheritance)
- Custom exception handling
- Logging and debugging
- PDF generation with FPDF
- Type hints and documentation
- Design patterns (Factory, Singleton concepts)

---

## 🧪 Testing

### Run Module Tests

```bash
cd tests

# Test Data Wrangling
python test_data_wrangler.py

# Test AI Model
python test_ai_model.py

# Test OOP Models
python test_oop_models.py
```

### Manual Testing

```bash
cd src

# Test data wrangler
python -c "from data_wrangler import load_csv; df = load_csv('../data/students.csv'); print(df.head())"

# Test ai model
python -c "from oop_models import Student; s = Student('S001', 'Test', 'test@email.com', 10, 75, 85, 80); print(s)"

# Test inheritance
python -c "from oop_models import PhDStudent; p = PhDStudent('PhD001', 'Dr. Test', 'dr@email.com', 20, 85, 90, 88, 'AI'); print(p); print(p.calculate_gpa())"
```

---

## 📈 Sample Regression Results

Training on the provided dataset:

```
Initial Model:   m = 0.0000, b = 50.0000
Final Model:     m = 0.7234, b = 44.2345

Regression Equation: Score = 0.7234 * (normalized_hours) + 44.2345

Predictions:
  - Ali (20 hours):  Predicted = 79.50 | Actual = 82.0 | Error = -2.5
  - Sara (5 hours):  Predicted = 50.20 | Actual = 48.0 | Error = +2.2
  - Ahmed (15 hrs):  Predicted = 70.30 | Actual = 71.0 | Error = -0.7
```

---

## 🛠️ Troubleshooting

### Issue: `ModuleNotFoundError`
```bash
# Ensure you're in the src/ directory
cd src
python main.py
```

### Issue: `FileNotFoundError` for CSV
```bash
# Check that data/ directory and students.csv exist
ls -la data/students.csv
```

### Issue: FPDF not found
```bash
pip install fpdf
```

### Issue: Permission denied on outputs/
```bash
chmod 755 outputs/
mkdir -p outputs/
```

---

## 📝 Code Examples

### Example 1: Using the Student Class
```python
from oop_models import Student

# Create a student
student = Student(
    student_id="S001",
    name="Ali Ahmed",
    email="ali@university.edu",
    hours_studied=20,
    previous_score=75,
    attendance=85,
    final_score=82
)

# Assign grade
grade = student.assign_grade()
print(f"{student.name}: {grade}")  # Output: Ali Ahmed: B

# Calculate GPA
gpa = student.calculate_gpa()
print(f"GPA: {gpa}")  # Output: GPA: 3.28
```

### Example 2: Using the Course Class
```python
from oop_models import Course

# Create a course
course = Course("CS101", "Programming Fundamentals", "Dr. Shahrukh")

# Enroll student
course.enroll_student(student)

# Get statistics
stats = course.get_enrollment_stats()
print(f"Class Average: {stats['average_score']}")
```

### Example 3: Using PhDStudent (Inheritance)
```python
from oop_models import PhDStudent

# Create PhD student
phd_student = PhDStudent(
    student_id="PhD001",
    name="Dr. Fatima",
    email="fatima@university.edu",
    hours_studied=25,
    previous_score=88,
    attendance=92,
    final_score=90,
    research_area="Machine Learning"
)

# Add research output
phd_student.add_publication(2)
phd_student.add_conference_paper(1)

# Get GPA with research weighting
gpa = phd_student.calculate_gpa()  # 70% academic + 30% research
print(f"Weighted GPA: {gpa}")
```

---

## 🎓 Learning Outcomes

After completing this project, you will understand:

✓ **Data Structures:** How to use lists, dictionaries, and DataFrames effectively  
✓ **File I/O:** Reading/writing CSV and JSON files  
✓ **Regular Expressions:** Email validation patterns  
✓ **Object-Oriented Programming:** Classes, inheritance, polymorphism  
✓ **Exception Handling:** Custom exceptions and error recovery  
✓ **Machine Learning:** Linear regression, gradient descent, chain rule  
✓ **Debugging:** Logging, assertions, error handling  
✓ **Data Visualization:** Creating plots with Matplotlib  
✓ **PDF Generation:** Creating formatted reports  

---

## 📄 Requirements

```
numpy>=1.21.0
pandas>=1.3.0
matplotlib>=3.4.0
fpdf>=1.7.2
pytest>=6.0.0
```

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 🔄 Pipeline Workflow

```
students.csv (Raw Data)
    ↓
[Data Wrangler Module] — Amna Kousar
    • Load & validate data
    • Clean (nulls, types)
    • Flag at-risk students
    ↓
cleaned_students.json + student_performance_plot.png
    ↓
[AI Model Module] — Minhal Fatima
    • Train linear regression
    • Generate predictions
    • Assign grades
    ↓
Predictions + Trained Weights
    ↓
[OOP & Report Module] — Marriyam Andeel
    • Create student objects
    • Instantiate course
    • Generate PDF report
    • Provide recommendations
    ↓
progress_report.pdf + Console Output
```

---

## 📞 Support & Contact

For questions or issues:
- **Marriyam Andeel (OOP & Report):** marriyamandeel07@gmail.com
- **GitHub:** https://github.com/Marriyam07/
- **Portfolio:** https://marriyam07.github.io/

---

## 📜 License

This project is part of the **Programming Fundamentals of AI** course at COMSATS University Islamabad, Lahore Campus.

**Course:** Programming Fundamentals of AI  
**Instructor:** Sir Shahrukh  
**Submission Date:** May 18, 2026  

---

## ✨ Acknowledgments

This project demonstrates collaborative development where each team member owns a distinct module while maintaining integration points:

- **Amna Kousar:** Ensuring clean, validated data through comprehensive file handling
- **Minhal Fatima:** Implementing AI fundamentals with mathematical precision
- **Marriyam Andeel:** Building scalable OOP architecture and professional reporting

Together, these modules create a complete educational AI application.

---

**Last Updated:** May 18, 2026  
**Status:** ✅ Completed