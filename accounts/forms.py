from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class StudentRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)

    student_id = forms.CharField(
        max_length=20,
        required=True
    )

    faculty = forms.CharField(
        max_length=100,
        required=True
    )

    class Meta:
        model = CustomUser
        fields = (
            'username',
            'email',
            'student_id',
            'faculty',
        )