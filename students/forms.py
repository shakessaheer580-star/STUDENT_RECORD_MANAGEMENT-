from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'roll_number',
            'student_name',
            'age',
            'gender',
            'department',
            'email',
            'phone',
            'marks',
        ]
        labels = {
            'roll_number': 'Roll number',
            'student_name': 'Student name',
            'age': 'Age',
            'gender': 'Gender',
            'department': 'Department',
            'email': 'Email',
            'phone': 'Phone',
            'marks': 'Marks',
        }
        widgets = {
            'roll_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. STU-001',
            }),
            'student_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter the student name',
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter the student age',
                'min': 0,
            }),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'department': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter the department',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'name@example.com',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter the phone number',
            }),
            'marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0 to 100',
                'min': 0,
                'max': 100,
                'step': '0.01',
            }),
        }
