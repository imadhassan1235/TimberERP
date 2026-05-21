from django import forms
from .models import SellerKhata, BuyerKhata, WorkerKhata

class SellerKhataForm(forms.ModelForm):
    class Meta:
        model = SellerKhata
        fields = ['seller', 'date', 'transaction_type', 'amount', 'description']
        widgets = {
            'seller': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'transaction_type': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

class BuyerKhataForm(forms.ModelForm):
    class Meta:
        model = BuyerKhata
        fields = ['buyer', 'date', 'transaction_type', 'amount', 'description']
        widgets = {
            'buyer': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'transaction_type': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

class WorkerKhataForm(forms.ModelForm):
    class Meta:
        model = WorkerKhata
        fields = ['worker', 'date', 'transaction_type', 'amount', 'description']
        widgets = {
            'worker': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'transaction_type': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
