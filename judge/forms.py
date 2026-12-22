"""Forms for accounts and teacher exercise management."""

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import Exercise, TestCase

User = get_user_model()


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class ExerciseForm(forms.ModelForm):
    class Meta:
        model = Exercise
        fields = [
            'title',
            'slug',
            'description',
            'input_format',
            'output_format',
            'difficulty',
            'topic',
            'tags',
            'points',
            'starter_code',
            'solution_code',
            'solution_explanation',
            'hints',
            'hint_cost',
            'time_limit_seconds',
            'is_published',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6}),
            'input_format': forms.Textarea(attrs={'rows': 2}),
            'output_format': forms.Textarea(attrs={'rows': 2}),
            'starter_code': forms.Textarea(attrs={'rows': 6, 'class': 'code-input'}),
            'solution_code': forms.Textarea(attrs={'rows': 12, 'class': 'code-input'}),
            'solution_explanation': forms.Textarea(attrs={'rows': 3}),
            'hints': forms.Textarea(attrs={'rows': 3}),
        }


class TestCaseForm(forms.ModelForm):
    class Meta:
        model = TestCase
        fields = ['stdin', 'expected_stdout', 'is_sample', 'order']
        widgets = {
            'stdin': forms.Textarea(attrs={'rows': 3, 'class': 'code-input'}),
            'expected_stdout': forms.Textarea(attrs={'rows': 3, 'class': 'code-input'}),
        }
