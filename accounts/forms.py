from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, InternshipRequest


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    student_id = forms.CharField(max_length=10, required=False)
    faculty = forms.CharField(max_length=100, required=False)

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'student_id', 'faculty')


class InternshipRequestForm(forms.ModelForm):
    class Meta:
        model = InternshipRequest
        fields = ('company_name', 'position')
