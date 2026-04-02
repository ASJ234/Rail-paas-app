from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'priority']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input block w-full rounded-lg border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm bg-white',
                'placeholder': 'Enter task title...',
                'id': 'task-title-input',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-textarea block w-full rounded-lg border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm bg-white',
                'placeholder': 'Describe your task...',
                'rows': 3,
                'id': 'task-description-input',
            }),
            'status': forms.Select(attrs={
                'class': 'form-select block w-full rounded-lg border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm bg-white',
                'id': 'task-status-select',
            }),
            'priority': forms.Select(attrs={
                'class': 'form-select block w-full rounded-lg border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm bg-white',
                'id': 'task-priority-select',
            }),
        }
