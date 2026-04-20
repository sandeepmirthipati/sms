import json

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from analytics.services import get_or_create_prediction
from students.models import Student
from students.services import average_attendance, calculate_cgpa, calculate_sgpa, detect_trend, latest_alerts
from users.decorators import role_required
from users.models import User


@login_required
def home(request):
    if request.user.role == User.Role.ADMIN:
        return redirect("dashboard:admin-dashboard")
    if request.user.role == User.Role.FACULTY:
        return redirect("dashboard:faculty-dashboard")
    return redirect("dashboard:student-dashboard")


@login_required
@role_required("admin")
def admin_dashboard(request):
    students = Student.objects.select_related("user").all()
    predictions = [get_or_create_prediction(student) for student in students]
    distribution = {
        "Excellent": len([item for item in predictions if item.risk_level == "Excellent"]),
        "Good": len([item for item in predictions if item.risk_level == "Good"]),
        "Average": len([item for item in predictions if item.risk_level == "Average"]),
        "High Risk": len([item for item in predictions if item.risk_level == "High Risk"]),
    }
    context = {
        "total_students": students.count(),
        "high_risk_students": distribution["High Risk"],
        "faculty_count": User.objects.filter(role=User.Role.FACULTY).count(),
        "avg_cgpa": round(sum(calculate_cgpa(student) for student in students) / students.count(), 2) if students else 0,
        "distribution": json.dumps(distribution),
        "student_predictions": zip(students, predictions),
    }
    return render(request, "dashboard/admin_dashboard.html", context)


@login_required
@role_required("faculty", "admin")
def faculty_dashboard(request):
    students = Student.objects.select_related("user").all()
    rows = []
    for student in students:
        prediction = get_or_create_prediction(student)
        rows.append(
            {
                "student": student,
                "cgpa": calculate_cgpa(student),
                "attendance": average_attendance(student),
                "prediction": prediction,
            }
        )
    alerts = [row for row in rows if row["prediction"].risk_level == "High Risk"]
    return render(request, "dashboard/faculty_dashboard.html", {"rows": rows, "alerts": alerts})


@login_required
@role_required("student")
def student_dashboard(request):
    student = request.user.student_profile
    prediction = get_or_create_prediction(student)
    semester_pairs = list(
        student.marks.order_by("semester__number").values_list("semester__number", "semester_id").distinct()
    )
    context = {
        "student": student,
        "cgpa": calculate_cgpa(student),
        "attendance": average_attendance(student),
        "trend": detect_trend(student),
        "prediction": prediction,
        "alerts": latest_alerts(student),
        "semester_labels": json.dumps([pair[0] for pair in semester_pairs]),
        "sgpa_points": json.dumps([calculate_sgpa(student, pair[1]) for pair in semester_pairs]),
    }
    return render(request, "dashboard/student_dashboard.html", context)
