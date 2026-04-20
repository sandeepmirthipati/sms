from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Semester(models.Model):
    number = models.PositiveSmallIntegerField(unique=True)
    title = models.CharField(max_length=50)

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return f"Semester {self.number}"


class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student_profile")
    roll_number = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=100)
    batch = models.CharField(max_length=20)
    current_semester = models.ForeignKey(
        Semester,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="current_students",
    )
    guardian_name = models.CharField(max_length=150, blank=True)
    guardian_contact = models.CharField(max_length=20, blank=True)

    class Meta:
        ordering = ["roll_number"]

    def __str__(self):
        return f"{self.roll_number} - {self.user.get_full_name() or self.user.username}"


class Subject(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name="subjects")
    credits = models.PositiveSmallIntegerField()

    class Meta:
        ordering = ["semester__number", "code"]

    def __str__(self):
        return f"{self.code} - {self.name}"


class Marks(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="marks")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="marks")
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name="marks")
    internal_marks = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    external_marks = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    total_marks = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    grade = models.CharField(max_length=2)
    grade_points = models.DecimalField(max_digits=4, decimal_places=2, validators=[MinValueValidator(0)])
    recorded_at = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "subject", "semester")
        ordering = ["student__roll_number", "semester__number", "subject__code"]

    def __str__(self):
        return f"{self.student.roll_number} - {self.subject.code} - {self.grade}"


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendance_records")
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name="attendance_records")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="attendance_records")
    attended_classes = models.PositiveIntegerField(default=0)
    total_classes = models.PositiveIntegerField(default=0)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("student", "semester", "subject")
        ordering = ["student__roll_number", "semester__number"]

    def save(self, *args, **kwargs):
        self.percentage = round((self.attended_classes / self.total_classes) * 100, 2) if self.total_classes else 0
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.roll_number} - {self.subject.code} Attendance"


class Behavior(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="behaviors")
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name="behaviors")
    score = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    remarks = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("student", "semester")
        ordering = ["student__roll_number", "semester__number"]

    def __str__(self):
        return f"{self.student.roll_number} Behavior - S{self.semester.number}"


class Internship(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="internships")
    title = models.CharField(max_length=150)
    organization = models.CharField(max_length=150)
    duration_weeks = models.PositiveSmallIntegerField(default=4)
    completed = models.BooleanField(default=True)
    stipend = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    start_date = models.DateField()
    end_date = models.DateField()

    class Meta:
        ordering = ["-end_date"]

    def __str__(self):
        return f"{self.title} - {self.student.roll_number}"


class Certification(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="certifications")
    name = models.CharField(max_length=150)
    provider = models.CharField(max_length=150)
    issue_date = models.DateField()
    score = models.PositiveSmallIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )

    class Meta:
        ordering = ["-issue_date"]

    def __str__(self):
        return f"{self.name} - {self.student.roll_number}"

# Create your models here.
