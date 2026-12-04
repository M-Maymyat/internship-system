from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, InternshipRequest


class StudentRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.pop("autofocus", None)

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

class InternshipRequestForm(forms.ModelForm):
    class Meta:
        model = InternshipRequest
        fields = ("company_name", "position")
