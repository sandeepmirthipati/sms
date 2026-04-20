from django.urls import path

from .views import prediction_detail

app_name = "analytics"

urlpatterns = [
    path("student/<int:student_id>/", prediction_detail, name="detail"),
]
