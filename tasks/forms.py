from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'priority']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter task title...',
                'id': 'task-title-input',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Describe your task...',
                'rows': 3,
                'id': 'task-description-input',
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
                'id': 'task-status-select',
            }),
            'priority': forms.Select(attrs={
                'class': 'form-select',
                'id': 'task-priority-select',
            }),
        }
