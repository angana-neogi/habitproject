from django import forms
from .models import Habit

class HabitForm(forms.ModelForm):
    class Meta:
        model = Habit
        fields = ['name', 'reminder_time']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Read 20 minutes'}),
            'reminder_time': forms.TimeInput(attrs={'type': 'time'}),
        }
