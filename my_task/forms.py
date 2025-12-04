from django import forms
from .models import TaskModel


class TaskForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.label_suffix = ""

    class Meta:
        model = TaskModel
        fields = ['name', 'description', 'completed']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'text-field',
                'placeholder': 'Título da tarefa'
            }),

            'description': forms.Textarea(attrs={
                'class': 'text-field',
                'rows': 4,
                'placeholder': 'Descrição detalhada...'
            }),

            'completed': forms.CheckboxInput(attrs={
                'class': 'checkbox-field'
            })
        }

        labels = {
            'name': 'Nome',
            'description': 'Detalhes',
            'completed': 'Concluída'
        }
