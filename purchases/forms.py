from django import forms
from .models import Purchase

class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['date', 'seller', 'wood_type', 'bundle_count', 'quantity',
                  'size', 'rate', 'total_amount', 'payment_method',
                  'cheque_number', 'remaining_amount', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'seller': forms.Select(attrs={'class': 'form-select'}),
            'wood_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Shisham, Teak'}),
            'bundle_count': forms.NumberInput(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'size': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 4x2, 6x3'}),
            'rate': forms.NumberInput(attrs={'class': 'form-control'}),
            'total_amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'payment_method': forms.Select(attrs={'class': 'form-select'}),
            'cheque_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Cheque number if applicable'}),
            'remaining_amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
