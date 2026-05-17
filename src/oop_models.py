"""
═══════════════════════════════════════════════════════════════════════════════
  OOP MODELS MODULE — Marriyam Andeel (SP24-bai-050)
═══════════════════════════════════════════════════════════════════════════════

Topics Covered:
  • Object-Oriented Programming (Classes, Inheritance, Polymorphism)
  • Exception Handling (Custom Exceptions, try/except/finally)
  • Debugging (assertions, logging, error messages)
  • Data Validation

This module defines the core classes used in the Student Performance Tracker:
  - Course: Represents a course with enrollment and grading logic
  - Student: Base class for regular students with progress tracking
  - PhDStudent: Derived class for PhD students with advanced metrics
"""

import logging
from datetime import datetime
from typing import List, Optional, Dict, Any


# ─────────────────────────────────────────────────────────────────────────────
# CUSTOM EXCEPTIONS
# ─────────────────────────────────────────────────────────────────────────────

class InvalidScoreError(Exception):
    """Raised when a score is outside the valid range [0, 100]."""
    pass


class InvalidAttendanceError(Exception):
    """Raised when attendance percentage is outside valid range [0, 100]."""
    pass


class StudentNotEnrolledError(Exception):
    """Raised when attempting to access a student not enrolled in the course."""
    pass


class InvalidEmailError(Exception):
    """Raised when an email address is invalid."""
    pass


# ─────────────────────────────────────────────────────────────────────────────
# LOGGING CONFIGURATION
# ─────────────────────────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.DEBUG,
    format='[%(levelname)s] %(asctime)s — %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────────────────────────────────────
# COURSE CLASS
# ─────────────────────────────────────────────────────────────────────────────

class Course:
    """
    Represents a course with enrollment, grading, and statistics.

    Attributes:
        course_id (str): Unique course identifier
        course_name (str): Name of the course
        instructor (str): Instructor name
        credits (int): Credit hours for the course
        enrolled_students (dict): Dictionary mapping student_id to Student objects
        max_score (float): Maximum possible score (default 100)

    Methods:
        enroll_student(): Add a student to the course
        remove_student(): Drop a student from the course
        get_class_average(): Calculate average score of enrolled students
        get_at_risk_count(): Count students with status "AT RISK"
    """

    def __init__(self, course_id: str, course_name: str, instructor: str,
                 credits: int = 3, max_score: float = 100.0):
        """
        Initialize a Course object.

        Args:
            course_id: Unique identifier (e.g., "CS101")
            course_name: Full course name (e.g., "Programming Fundamentals")
            instructor: Instructor name
            credits: Credit hours (default 3)
            max_score: Maximum possible score (default 100)

        Raises:
            ValueError: If credits < 0 or max_score <= 0
        """
        if credits < 0:
            raise ValueError("Credits cannot be negative.")
        if max_score <= 0:
            raise ValueError("Maximum score must be positive.")

        self.course_id = course_id
        self.course_name = course_name
        self.instructor = instructor
        self.credits = credits
        self.max_score = max_score
        self.enrolled_students = {}  # {student_id: Student object}
        self.created_at = datetime.now()

        logger.debug(f"Course created: {course_id} — {course_name} "
                     f"(Instructor: {instructor}, Credits: {credits})")

    def enroll_student(self, student: 'Student') -> None:
        """
        Enroll a student in this course.

        Args:
            student: Student object to enroll

        Raises:
            ValueError: If student is already enrolled
        """
        if student.student_id in self.enrolled_students:
            raise ValueError(f"Student {student.student_id} is already enrolled.")

        self.enrolled_students[student.student_id] = student
        logger.info(f"Student {student.name} ({student.student_id}) "
                   f"enrolled in {self.course_id}")

    def remove_student(self, student_id: str) -> None:
        """
        Remove a student from the course.

        Args:
            student_id: ID of student to remove

        Raises:
            StudentNotEnrolledError: If student is not enrolled
        """
        if student_id not in self.enrolled_students:
            raise StudentNotEnrolledError(
                f"Student {student_id} is not enrolled in {self.course_id}."
            )

        student_name = self.enrolled_students[student_id].name
        del self.enrolled_students[student_id]
        logger.info(f"Student {student_name} removed from {self.course_id}")

    def get_class_average(self) -> float:
        """
        Calculate the average final score of all enrolled students.

        Returns:
            float: Average score (0.0 if no students enrolled)
        """
        if not self.enrolled_students:
            logger.warning(f"No students enrolled in {self.course_id}")
            return 0.0

        total_score = sum(
            student.final_score for student in self.enrolled_students.values()
        )
        average = total_score / len(self.enrolled_students)
        return round(average, 2)

    def get_at_risk_count(self) -> int:
        """
        Count the number of at-risk students in the course.

        Returns:
            int: Number of students with status "AT RISK"
        """
        count = sum(
            1 for student in self.enrolled_students.values()
            if student.status == "AT RISK"
        )
        return count

    def get_enrollment_stats(self) -> Dict[str, Any]:
        """
        Get comprehensive enrollment and performance statistics.

        Returns:
            dict: Statistics including enrollment count, averages, and risk info
        """
        if not self.enrolled_students:
            return {
                "enrolled": 0,
                "average_score": 0.0,
                "at_risk_count": 0,
                "on_track_count": 0
            }

        students = list(self.enrolled_students.values())
        at_risk = sum(1 for s in students if s.status == "AT RISK")
        on_track = len(students) - at_risk

        return {
            "course_id": self.course_id,
            "enrolled": len(students),
            "average_score": self.get_class_average(),
            "at_risk_count": at_risk,
            "on_track_count": on_track,
            "average_attendance": round(
                sum(s.attendance for s in students) / len(students), 2
            )
        }

    def __repr__(self) -> str:
        """String representation of the Course."""
        return (f"Course(id='{self.course_id}', name='{self.course_name}', "
                f"enrolled={len(self.enrolled_students)})")


# ─────────────────────────────────────────────────────────────────────────────
# STUDENT CLASS (Base Class)
# ─────────────────────────────────────────────────────────────────────────────

class Student:
    """
    Base class representing a student with performance tracking.

    Attributes:
        student_id (str): Unique student identifier
        name (str): Student's full name
        email (str): Student's email address
        hours_studied (float): Total hours studied
        previous_score (float): Score from previous assessment
        attendance (float): Attendance percentage
        final_score (float): Final exam/course score
        status (str): "On Track" or "AT RISK"
        predicted_score (float): ML model prediction
        grade (str): Letter grade (A, B, C, D, F)

    Methods:
        validate_score(): Check if score is in valid range
        validate_attendance(): Check if attendance % is valid
        set_final_score(): Set the final score with validation
        is_at_risk(): Determine if student is at risk
        calculate_gpa(): Compute GPA from score (base implementation)
    """

    def __init__(self, student_id: str, name: str, email: str,
                 hours_studied: float, previous_score: float,
                 attendance: float, final_score: float):
        """
        Initialize a Student object.

        Args:
            student_id: Unique identifier
            name: Full name
            email: Email address
            hours_studied: Hours of study
            previous_score: Previous assessment score
            attendance: Attendance percentage (0-100)
            final_score: Final score (0-100)

        Raises:
            InvalidScoreError: If any score is out of range
            InvalidAttendanceError: If attendance is out of range
        """
        self.student_id = student_id
        self.name = name
        self.email = email
        self.hours_studied = float(hours_studied)
        self.attendance = float(attendance)
        self.final_score = float(final_score)
        self.previous_score = float(previous_score)
        self.predicted_score = None
        self.predicted_grade = None
        self.actual_grade = None
        self.status = None
        self.enrolled_courses = []
        self.created_at = datetime.now()

        # Validate input values
        self.validate_score(previous_score, "previous_score")
        self.validate_score(final_score, "final_score")
        self.validate_attendance(attendance)

        # Determine status
        self._determine_status()

        logger.debug(f"Student created: {name} ({student_id}) | "
                    f"Hours: {hours_studied}, Attendance: {attendance}%")

    @staticmethod
    def validate_score(score: float, field_name: str = "score") -> None:
        """
        Validate that a score is within acceptable range [0, 100].

        Args:
            score: Score to validate
            field_name: Name of the field (for error messages)

        Raises:
            InvalidScoreError: If score is out of range
        """
        if not (0 <= score <= 100):
            raise InvalidScoreError(
                f"Invalid {field_name}: {score}. Must be between 0 and 100."
            )

    @staticmethod
    def validate_attendance(attendance: float) -> None:
        """
        Validate that attendance is within acceptable range [0, 100].

        Args:
            attendance: Attendance percentage to validate

        Raises:
            InvalidAttendanceError: If attendance is out of range
        """
        if not (0 <= attendance <= 100):
            raise InvalidAttendanceError(
                f"Invalid attendance: {attendance}%. Must be between 0 and 100."
            )

    def set_final_score(self, score: float) -> None:
        """
        Set the final score with validation.

        Args:
            score: Final score to set

        Raises:
            InvalidScoreError: If score is invalid
        """
        self.validate_score(score, "final_score")
        self.final_score = score
        self._determine_status()
        logger.info(f"Final score updated for {self.name}: {score}")

    def _determine_status(self) -> None:
        """
        Determine if student is "On Track" or "AT RISK".
        At risk: hours_studied < 5 AND attendance < 50%
        """
        if self.hours_studied < 5 and self.attendance < 50:
            self.status = "AT RISK"
        else:
            self.status = "On Track"

    def set_predictions(self, predicted_score: float, predicted_grade: str) -> None:
        """
        Set ML model predictions.

        Args:
            predicted_score: Model's predicted final score
            predicted_grade: Model's predicted letter grade
        """
        self.validate_score(predicted_score, "predicted_score")
        self.predicted_score = round(predicted_score, 2)
        self.predicted_grade = predicted_grade
        logger.debug(f"{self.name}: Prediction set to {predicted_score} ({predicted_grade})")

    def assign_grade(self, score: Optional[float] = None) -> str:
        """
        Assign a letter grade based on score using standard grading scale.

        Args:
            score: Score to grade (uses final_score if not provided)

        Returns:
            str: Letter grade (A, B, C, D, F)
        """
        if score is None:
            score = self.final_score

        if score >= 85:
            grade = "A"
        elif score >= 70:
            grade = "B"
        elif score >= 55:
            grade = "C"
        elif score >= 40:
            grade = "D"
        else:
            grade = "F"

        self.actual_grade = grade
        return grade

    def calculate_gpa(self, max_gpa: float = 4.0) -> float:
        """
        Calculate GPA based on final score.
        Formula: GPA = (Final_Score / 100) * max_GPA

        Args:
            max_gpa: Maximum GPA value (default 4.0)

        Returns:
            float: Calculated GPA (0.0 to max_gpa)
        """
        gpa = (self.final_score / 100) * max_gpa
        return round(gpa, 2)

    def enroll_in_course(self, course: Course) -> None:
        """
        Enroll this student in a course.

        Args:
            course: Course object to enroll in
        """
        if course.course_id not in [c.course_id for c in self.enrolled_courses]:
            self.enrolled_courses.append(course)
            course.enroll_student(self)

    def get_summary(self) -> Dict[str, Any]:
        """
        Get a summary of student's key metrics.

        Returns:
            dict: Summary of student's performance
        """
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
            "hours_studied": self.hours_studied,
            "attendance_%": self.attendance,
            "previous_score": self.previous_score,
            "final_score": self.final_score,
            "predicted_score": self.predicted_score,
            "actual_grade": self.actual_grade,
            "predicted_grade": self.predicted_grade,
            "status": self.status,
            "gpa": self.calculate_gpa()
        }

    def __repr__(self) -> str:
        """String representation of the Student."""
        return (f"Student(id='{self.student_id}', name='{self.name}', "
                f"score={self.final_score}, status='{self.status}')")

    def __str__(self) -> str:
        """Human-readable string representation."""
        return (f"{self.name:<15} | Score: {self.final_score:>6.1f} | "
               f"Grade: {self.actual_grade} | Status: {self.status:<10}")


# ─────────────────────────────────────────────────────────────────────────────
# PHDSTUDENT CLASS (Derived Class)
# ─────────────────────────────────────────────────────────────────────────────

class PhDStudent(Student):
    """
    Derived class representing a PhD student.
    Extends Student with advanced research and publication tracking.

    Additional Attributes:
        research_area (str): Area of research
        publications (int): Number of publications
        conference_papers (int): Number of conference presentations
        research_score (float): Research productivity score

    Additional Methods:
        calculate_gpa(): Override to weight research metrics
        add_publication(): Record a new publication
        get_research_productivity(): Calculate research output metrics
    """

    def __init__(self, student_id: str, name: str, email: str,
                 hours_studied: float, previous_score: float,
                 attendance: float, final_score: float,
                 research_area: str = "Unspecified"):
        """
        Initialize a PhDStudent object.

        Args:
            student_id: Unique identifier
            name: Full name
            email: Email address
            hours_studied: Hours of study
            previous_score: Previous assessment score
            attendance: Attendance percentage
            final_score: Final score
            research_area: Area of research specialization

        Raises:
            InvalidScoreError: If any score is out of range
            InvalidAttendanceError: If attendance is out of range
        """
        super().__init__(student_id, name, email, hours_studied,
                        previous_score, attendance, final_score)

        self.research_area = research_area
        self.publications = 0
        self.conference_papers = 0
        self.research_score = 0.0

        logger.debug(f"PhDStudent created: {name} | Research: {research_area}")

    def add_publication(self, publication_count: int = 1) -> None:
        """
        Record new publications.

        Args:
            publication_count: Number of publications to add (default 1)
        """
        if publication_count < 0:
            raise ValueError("Publication count cannot be negative.")

        self.publications += publication_count
        self._update_research_score()
        logger.info(f"{self.name}: +{publication_count} publication(s) "
                   f"(Total: {self.publications})")

    def add_conference_paper(self, paper_count: int = 1) -> None:
        """
        Record new conference presentations.

        Args:
            paper_count: Number of conference papers to add (default 1)
        """
        if paper_count < 0:
            raise ValueError("Conference paper count cannot be negative.")

        self.conference_papers += paper_count
        self._update_research_score()
        logger.info(f"{self.name}: +{paper_count} conference paper(s) "
                   f"(Total: {self.conference_papers})")

    def _update_research_score(self) -> None:
        """
        Update research score based on publications and conference papers.
        Formula: research_score = (publications * 5) + (conference_papers * 3)
        Capped at 100.
        """
        self.research_score = min(
            (self.publications * 5) + (self.conference_papers * 3),
            100.0
        )

    def calculate_gpa(self, max_gpa: float = 4.0) -> float:
        """
        Calculate GPA for PhD student with research component.
        Formula: GPA = (0.7 * academic_gpa) + (0.3 * research_contribution)

        Args:
            max_gpa: Maximum GPA value (default 4.0)

        Returns:
            float: Weighted GPA incorporating research output
        """
        academic_gpa = (self.final_score / 100) * max_gpa
        research_contribution = (self.research_score / 100) * max_gpa
        weighted_gpa = (0.7 * academic_gpa) + (0.3 * research_contribution)
        return round(weighted_gpa, 2)

    def get_research_productivity(self) -> Dict[str, Any]:
        """
        Get research productivity metrics.

        Returns:
            dict: Research metrics and productivity score
        """
        return {
            "research_area": self.research_area,
            "publications": self.publications,
            "conference_papers": self.conference_papers,
            "research_score": self.research_score,
            "total_outputs": self.publications + self.conference_papers
        }

    def get_summary(self) -> Dict[str, Any]:
        """
        Get comprehensive summary including research metrics.

        Returns:
            dict: Extended summary with research components
        """
        base_summary = super().get_summary()
        base_summary.update({
            "research_area": self.research_area,
            "publications": self.publications,
            "conference_papers": self.conference_papers,
            "research_score": self.research_score,
            "student_type": "PhD"
        })
        return base_summary

    def __repr__(self) -> str:
        """String representation of the PhDStudent."""
        return (f"PhDStudent(id='{self.student_id}', name='{self.name}', "
                f"research='{self.research_area}', pubs={self.publications})")

    def __str__(self) -> str:
        """Human-readable string representation."""
        return (f"{self.name:<15} | Score: {self.final_score:>6.1f} | "
               f"Grade: {self.actual_grade} | Research: {self.research_area} "
               f"({self.publications} pubs)")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE USAGE & TESTING
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("  OOP MODELS MODULE — Testing")
    print("=" * 70 + "\n")

    try:
        # Create a course
        cs101 = Course("CS101", "Programming Fundamentals",
                      "Dr. Shahrukh", credits=4)
        print(f"✓ Created: {cs101}\n")

        # Create students
        student1 = Student("S001", "Ali Ahmed", "ali@university.edu",
                          20, 75, 85, 82)
        student1.assign_grade()
        print(f"✓ Created: {student1}")

        student2 = Student("S002", "Sara Khan", "sara@university.edu",
                          5, 40, 45, 48)
        student2.assign_grade()
        print(f"✓ Created: {student2}\n")

        # Create PhD student
        phd_student = PhDStudent("PhD001", "Dr. Fatima", "fatima@university.edu",
                               25, 88, 92, 90, research_area="Machine Learning")
        phd_student.assign_grade()
        phd_student.add_publication(2)
        phd_student.add_conference_paper(1)
        print(f"✓ Created: {phd_student}")
        print(f"  Research: {phd_student.get_research_productivity()}")
        print(f"  GPA (with research): {phd_student.calculate_gpa()}\n")

        # Enroll students in course
        student1.enroll_in_course(cs101)
        student2.enroll_in_course(cs101)
        phd_student.enroll_in_course(cs101)

        # Get course statistics
        stats = cs101.get_enrollment_stats()
        print(f"Course Statistics: {stats}\n")

        # Test error handling
        print("Testing Exception Handling:")
        try:
            invalid_student = Student("S003", "Test", "test@email.com",
                                     10, 150, 50, 60)  # Invalid score
        except InvalidScoreError as e:
            print(f"✓ Caught InvalidScoreError: {e}\n")

    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"✗ Error: {e}\n")

    print("=" * 70)
    print("  All tests completed!")
    print("=" * 70 + "\n")