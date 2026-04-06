from django.forms import ModelForm, TextInput, CheckboxInput, Textarea
from .models import Todo

class TodoForm(ModelForm):
    class Meta:
        model = Todo
        fields = [
            'todo',
            'description',
        ]

        widgets = {
            'todo': TextInput(attrs={'class': 'form-control'}),
            'description': Textarea(attrs={'class': 'form-control'})
        }


class TodoUpdateForm(ModelForm):
    class Meta:
        model = Todo
        fields = [
            'todo',
            'description',
            'status'
        ]

        widgets = {
            'todo': TextInput(attrs={'class': 'form-control'}),
            'description': Textarea(attrs={'class': 'form-control'}),
            'status': CheckboxInput(attrs={'class': 'form-check-input'})
        }