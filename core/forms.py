from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title"]  # on ne demande que le titre; completed=False par défaut
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Nouvelle tâche…"})
        }
