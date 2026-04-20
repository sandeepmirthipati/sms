from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from analytics.services import get_or_create_prediction
from students.forms import CertificationForm, InternshipForm
from students.models import Student
from students.services import average_attendance, calculate_cgpa
from users.decorators import role_required

from .forms import AttendanceEntryForm, BehaviorEntryForm, MarksEntryForm


@login_required
@role_required("faculty", "admin")
def faculty_workspace(request):
    marks_form = MarksEntryForm(prefix="marks")
    attendance_form = AttendanceEntryForm(prefix="attendance")
    behavior_form = BehaviorEntryForm(prefix="behavior")
    internship_form = InternshipForm(prefix="internship")
    certification_form = CertificationForm(prefix="certification")

    if request.method == "POST":
        if "save_marks" in request.POST:
            marks_form = MarksEntryForm(request.POST, prefix="marks")
            if marks_form.is_valid():
                marks_form.save()
                messages.success(request, "Marks saved successfully.")
                return redirect("faculty:workspace")
        elif "save_attendance" in request.POST:
            attendance_form = AttendanceEntryForm(request.POST, prefix="attendance")
            if attendance_form.is_valid():
                attendance_form.save()
                messages.success(request, "Attendance updated successfully.")
                return redirect("faculty:workspace")
        elif "save_behavior" in request.POST:
            behavior_form = BehaviorEntryForm(request.POST, prefix="behavior")
            if behavior_form.is_valid():
                behavior_form.save()
                messages.success(request, "Behavior entry saved successfully.")
                return redirect("faculty:workspace")
        elif "save_internship" in request.POST:
            internship_form = InternshipForm(request.POST, prefix="internship")
            if internship_form.is_valid():
                internship_form.save()
                messages.success(request, "Internship saved successfully.")
                return redirect("faculty:workspace")
        elif "save_certification" in request.POST:
            certification_form = CertificationForm(request.POST, prefix="certification")
            if certification_form.is_valid():
                certification_form.save()
                messages.success(request, "Certification saved successfully.")
                return redirect("faculty:workspace")

    weak_students = []
    for student in Student.objects.select_related("user").all():
        prediction = get_or_create_prediction(student)
        if prediction.risk_level in {"High Risk", "Average"}:
            weak_students.append(
                {
                    "student": student,
                    "prediction": prediction,
                    "cgpa": calculate_cgpa(student),
                    "attendance": average_attendance(student),
                }
            )

    context = {
        "marks_form": marks_form,
        "attendance_form": attendance_form,
        "behavior_form": behavior_form,
        "internship_form": internship_form,
        "certification_form": certification_form,
        "weak_students": weak_students,
    }
    return render(request, "faculty/workspace.html", context)

# Create your views here.
