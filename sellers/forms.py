"""
Seller Forms
============
Forms handle user input and validation.
Django forms automatically generate HTML form fields.
"""

from django import forms
from .models import Seller


class SellerForm(forms.ModelForm):
    """
    ModelForm for Seller
    --------------------
    ModelForm automatically creates form fields from the model.
    We just specify which fields to include.
    """

    class Meta:
        model = Seller
        fields = ['name', 'phone', 'address', 'cnic', 'company_name']
        widgets = {
            # Add Bootstrap CSS classes to each field
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter seller name'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '03XX-XXXXXXX'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter address'}),
            'cnic': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'XXXXX-XXXXXXX-X'}),
            'company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Company name (optional)'}),
        }
