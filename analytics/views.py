from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, render

from students.models import Student

from .services import get_or_create_prediction


@login_required
def prediction_detail(request, student_id):
    student = get_object_or_404(Student.objects.select_related("user"), pk=student_id)
    if request.user.role == "student" and request.user.student_profile.id != student_id:
        raise PermissionDenied
    prediction = get_or_create_prediction(student)
    return render(request, "analytics/prediction_detail.html", {"student": student, "prediction": prediction})

# Create your views here.
