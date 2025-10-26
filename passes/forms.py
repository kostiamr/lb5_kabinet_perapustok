from django import forms
from .models import Employee, Pass, AccessLog

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ["full_name", "position", "photo"]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "ПІБ"}),
            "position": forms.TextInput(attrs={"class": "form-control", "placeholder": "Посада"}),
            "photo": forms.FileInput(attrs={"class": "form-control", "accept": "image/*"}),
        }


class PassForm(forms.ModelForm):
    class Meta:
        model = Pass
        fields = ["number", "type", "status", "employee"]
        widgets = {
            "number": forms.TextInput(attrs={"class": "form-control", "placeholder": "Номер перепустки"}),
            "type": forms.Select(attrs={"class": "form-control"}),
            "status": forms.Select(attrs={"class": "form-control"}),
            "employee": forms.Select(attrs={"class": "form-control"}),
        }


class LogForm(forms.ModelForm):
    class Meta:
        model = AccessLog
        fields = ["pass_obj", "action", "note", "timestamp"]
        widgets = {
            "pass_obj": forms.Select(attrs={"class": "form-control"}),
            "action": forms.Select(attrs={"class": "form-control"}),
            "note": forms.TextInput(attrs={"class": "form-control", "placeholder": "Примітка (необов’язково)"}),
            "timestamp": forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
        }
