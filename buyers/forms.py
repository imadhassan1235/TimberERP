from django import forms
from .models import Buyer

class BuyerForm(forms.ModelForm):
    class Meta:
        model = Buyer
        fields = ['name', 'phone', 'address', 'shop_company_name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Buyer name'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '03XX-XXXXXXX'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'shop_company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Shop or company name'}),
        }
