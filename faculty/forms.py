from django import forms

from students.models import Attendance, Behavior, Marks


class MarksEntryForm(forms.ModelForm):
    class Meta:
        model = Marks
        fields = ["student", "subject", "semester", "internal_marks", "external_marks", "total_marks", "grade", "grade_points"]
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "subject": forms.Select(attrs={"class": "form-select"}),
            "semester": forms.Select(attrs={"class": "form-select"}),
            "internal_marks": forms.NumberInput(attrs={"class": "form-control"}),
            "external_marks": forms.NumberInput(attrs={"class": "form-control"}),
            "total_marks": forms.NumberInput(attrs={"class": "form-control"}),
            "grade": forms.TextInput(attrs={"class": "form-control"}),
            "grade_points": forms.NumberInput(attrs={"class": "form-control"}),
        }


class AttendanceEntryForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ["student", "subject", "semester", "attended_classes", "total_classes"]
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "subject": forms.Select(attrs={"class": "form-select"}),
            "semester": forms.Select(attrs={"class": "form-select"}),
            "attended_classes": forms.NumberInput(attrs={"class": "form-control"}),
            "total_classes": forms.NumberInput(attrs={"class": "form-control"}),
        }


class BehaviorEntryForm(forms.ModelForm):
    class Meta:
        model = Behavior
        fields = ["student", "semester", "score", "remarks"]
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "semester": forms.Select(attrs={"class": "form-select"}),
            "score": forms.NumberInput(attrs={"class": "form-control"}),
            "remarks": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }
