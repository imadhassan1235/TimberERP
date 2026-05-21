from django import forms
from .models import Worker

class WorkerForm(forms.ModelForm):
    class Meta:
        model = Worker
        fields = ['name', 'phone', 'address', 'skill_type', 'payment_method']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'skill_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Cutter, Loader, Driver'}),
            'payment_method': forms.Select(attrs={'class': 'form-select'}),
        }
