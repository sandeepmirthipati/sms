from django.urls import path

from .views import admin_dashboard, faculty_dashboard, home, student_dashboard

app_name = "dashboard"

urlpatterns = [
    path("", home, name="home"),
    path("admin-dashboard/", admin_dashboard, name="admin-dashboard"),
    path("faculty-dashboard/", faculty_dashboard, name="faculty-dashboard"),
    path("student-dashboard/", student_dashboard, name="student-dashboard"),
]
