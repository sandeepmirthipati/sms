from datetime import date
from decimal import Decimal

from django.core.management.base import BaseCommand

from faculty.models import Faculty
from students.models import Attendance, Behavior, Certification, Internship, Marks, Semester, Student, Subject
from users.models import User


class Command(BaseCommand):
    help = "Populate the project with demo users and monitoring data."

    def handle(self, *args, **options):
        admin_user, _ = User.objects.get_or_create(
            username="admin1",
            defaults={
                "first_name": "System",
                "last_name": "Admin",
                "role": User.Role.ADMIN,
                "is_staff": True,
                "is_superuser": True,
                "email": "admin@example.com",
            },
        )
        admin_user.set_password("admin123")
        admin_user.save()

        faculty_user, _ = User.objects.get_or_create(
            username="faculty1",
            defaults={
                "first_name": "Meera",
                "last_name": "Rao",
                "role": User.Role.FACULTY,
                "email": "faculty@example.com",
            },
        )
        faculty_user.set_password("faculty123")
        faculty_user.save()

        student_user, _ = User.objects.get_or_create(
            username="student1",
            defaults={
                "first_name": "Aarav",
                "last_name": "Sharma",
                "role": User.Role.STUDENT,
                "email": "student@example.com",
            },
        )
        student_user.set_password("student123")
        student_user.save()

        sem1, _ = Semester.objects.get_or_create(number=1, defaults={"title": "Semester 1"})
        sem2, _ = Semester.objects.get_or_create(number=2, defaults={"title": "Semester 2"})

        maths, _ = Subject.objects.get_or_create(code="MATH101", defaults={"name": "Engineering Mathematics", "semester": sem1, "credits": 4})
        physics, _ = Subject.objects.get_or_create(code="PHY101", defaults={"name": "Applied Physics", "semester": sem1, "credits": 3})
        python_sub, _ = Subject.objects.get_or_create(code="CSE201", defaults={"name": "Python Programming", "semester": sem2, "credits": 4})

        student, _ = Student.objects.get_or_create(
            user=student_user,
            defaults={
                "roll_number": "22CSE001",
                "department": "Computer Science",
                "batch": "2022-2026",
                "current_semester": sem2,
                "guardian_name": "Rakesh Sharma",
                "guardian_contact": "9999999999",
            },
        )

        faculty, _ = Faculty.objects.get_or_create(
            user=faculty_user,
            defaults={
                "employee_id": "FAC001",
                "department": "Computer Science",
                "designation": "Assistant Professor",
            },
        )
        faculty.subjects.set([maths, physics, python_sub])

        marks_payload = [
            (maths, sem1, 24, 56, 80, "A", Decimal("8.50")),
            (physics, sem1, 21, 52, 73, "B", Decimal("7.50")),
            (python_sub, sem2, 27, 60, 87, "A", Decimal("9.00")),
        ]
        for subject, semester, internal, external, total, grade, points in marks_payload:
            Marks.objects.update_or_create(
                student=student,
                subject=subject,
                semester=semester,
                defaults={
                    "internal_marks": internal,
                    "external_marks": external,
                    "total_marks": total,
                    "grade": grade,
                    "grade_points": points,
                },
            )
            Attendance.objects.update_or_create(
                student=student,
                subject=subject,
                semester=semester,
                defaults={"attended_classes": 42, "total_classes": 50},
            )

        Behavior.objects.update_or_create(
            student=student,
            semester=sem2,
            defaults={"score": 8, "remarks": "Participates consistently in labs and tutorials."},
        )
        Internship.objects.get_or_create(
            student=student,
            title="Web Development Intern",
            defaults={
                "organization": "TechNova",
                "duration_weeks": 8,
                "completed": True,
                "stipend": Decimal("15000.00"),
                "start_date": date(2025, 5, 1),
                "end_date": date(2025, 6, 30),
            },
        )
        Certification.objects.get_or_create(
            student=student,
            name="Data Structures Certification",
            defaults={"provider": "NPTEL", "issue_date": date(2025, 7, 10), "score": 88},
        )

        self.stdout.write(self.style.SUCCESS("Demo data created."))
