import csv

from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from analytics.services import get_or_create_prediction

from .forms import StudentSearchForm
from .models import Student
from .services import average_attendance, calculate_cgpa, calculate_sgpa, detect_trend, latest_alerts
from users.decorators import role_required


@login_required
@role_required("admin", "faculty")
def student_list(request):
    form = StudentSearchForm(request.GET or None)
    queryset = Student.objects.select_related("user", "current_semester").all()
    students = []
    if form.is_valid():
        query = form.cleaned_data.get("query")
        risk = form.cleaned_data.get("risk")
        if query:
            queryset = queryset.filter(
                Q(user__first_name__icontains=query)
                | Q(user__last_name__icontains=query)
                | Q(roll_number__icontains=query)
                | Q(department__icontains=query)
            )
        for student in queryset:
            prediction = get_or_create_prediction(student)
            if risk and prediction.risk_level != risk:
                continue
            students.append((student, prediction))
    else:
        students = [(student, get_or_create_prediction(student)) for student in queryset]
    return render(request, "students/student_list.html", {"form": form, "student_rows": students})


@login_required
@role_required("admin", "faculty")
def student_detail(request, pk):
    student = get_object_or_404(Student.objects.select_related("user", "current_semester"), pk=pk)
    prediction = get_or_create_prediction(student)
    semester_pairs = list(
        student.marks.order_by("semester__number")
        .values_list("semester__number", "semester_id")
        .distinct()
    )
    sgpa_data = [{"semester": number, "sgpa": calculate_sgpa(student, semester_id)} for number, semester_id in semester_pairs]
    context = {
        "student": student,
        "prediction": prediction,
        "cgpa": calculate_cgpa(student),
        "trend": detect_trend(student),
        "attendance": average_attendance(student),
        "alerts": latest_alerts(student),
        "sgpa_data": sgpa_data,
    }
    return render(request, "students/student_detail.html", context)


@login_required
@role_required("admin", "faculty")
def student_report_csv(request, pk):
    student = get_object_or_404(Student.objects.select_related("user"), pk=pk)
    prediction = get_or_create_prediction(student)
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{student.roll_number}_report.csv"'
    writer = csv.writer(response)
    writer.writerow(["Student", student.user.get_full_name() or student.user.username])
    writer.writerow(["Roll Number", student.roll_number])
    writer.writerow(["Department", student.department])
    writer.writerow(["CGPA", calculate_cgpa(student)])
    writer.writerow(["Attendance", average_attendance(student)])
    writer.writerow(["Risk Level", prediction.risk_level])
    writer.writerow(["Recommendation", prediction.suggestion])
    return response

# Create your views here.
