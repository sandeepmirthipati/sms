from statistics import mean

from .models import Student


def calculate_sgpa(student, semester):
    records = student.marks.filter(semester_id=semester).select_related("subject")
    total_credit_points = 0
    total_credits = 0
    for record in records:
        credits = record.subject.credits
        total_credit_points += float(record.grade_points) * credits
        total_credits += credits
    return round(total_credit_points / total_credits, 2) if total_credits else 0


def calculate_cgpa(student):
    semesters = student.marks.values_list("semester_id", flat=True).distinct()
    sgpa_values = [calculate_sgpa(student, semester) for semester in semesters]
    return round(mean(sgpa_values), 2) if sgpa_values else 0


def detect_trend(student):
    semester_ids = list(student.marks.order_by("semester__number").values_list("semester_id", flat=True).distinct())
    values = [calculate_sgpa(student, semester_id) for semester_id in semester_ids]
    if len(values) < 2:
        return "Stable"
    if values[-1] > values[-2]:
        return "Increasing"
    if values[-1] < values[-2]:
        return "Decreasing"
    return "Stable"


def average_attendance(student: Student):
    percentages = list(student.attendance_records.values_list("percentage", flat=True))
    return round(float(mean(percentages)), 2) if percentages else 0


def average_behavior(student: Student):
    scores = list(student.behaviors.values_list("score", flat=True))
    return round(mean(scores), 2) if scores else 0


def latest_alerts(student: Student):
    alerts = []
    cgpa = calculate_cgpa(student)
    attendance = average_attendance(student)
    if cgpa and cgpa < 6:
        alerts.append("CGPA is below 6.0 and needs intervention.")
    if attendance and attendance < 75:
        alerts.append("Attendance is below 75% and may impact eligibility.")
    return alerts
