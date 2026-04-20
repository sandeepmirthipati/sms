from django.urls import path

from .views import faculty_workspace

app_name = "faculty"

urlpatterns = [
    path("workspace/", faculty_workspace, name="workspace"),
]
