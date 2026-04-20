from django import forms

from .models import Certification, Internship


class StudentSearchForm(forms.Form):
    query = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Search by name, roll number, or department",
            }
        ),
    )


class InternshipForm(forms.ModelForm):
    class Meta:
        model = Internship
        fields = [
            "student",
            "title",
            "organization",
            "duration_weeks",
            "completed",
            "stipend",
            "start_date",
            "end_date",
        ]
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "organization": forms.TextInput(attrs={"class": "form-control"}),
            "duration_weeks": forms.NumberInput(attrs={"class": "form-control"}),
            "completed": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "stipend": forms.NumberInput(attrs={"class": "form-control"}),
            "start_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "end_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }


class CertificationForm(forms.ModelForm):
    class Meta:
        model = Certification
        fields = ["student", "name", "provider", "issue_date", "score"]
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "provider": forms.TextInput(attrs={"class": "form-control"}),
            "issue_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "score": forms.NumberInput(attrs={"class": "form-control"}),
        }
    risk = forms.ChoiceField(
        required=False,
        choices=[
            ("", "All Risk Levels"),
            ("High Risk", "High Risk"),
            ("Average", "Average"),
            ("Good", "Good"),
            ("Excellent", "Excellent"),
        ],
        widget=forms.Select(attrs={"class": "form-select"}),
    )
