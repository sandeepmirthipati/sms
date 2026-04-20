from django.db import models

from students.models import Student


class Prediction(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name="prediction")
    score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    risk_level = models.CharField(max_length=20)
    suggestion = models.TextField()
    trend = models.CharField(max_length=20, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["risk_level", "-updated_at"]

    def __str__(self):
        return f"{self.student.roll_number} - {self.risk_level}"

# Create your models here.
