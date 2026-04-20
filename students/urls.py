from django.urls import path

from .views import student_detail, student_list, student_report_csv

app_name = "students"

urlpatterns = [
    path("", student_list, name="list"),
    path("<int:pk>/", student_detail, name="detail"),
    path("<int:pk>/report/", student_report_csv, name="report"),
]
