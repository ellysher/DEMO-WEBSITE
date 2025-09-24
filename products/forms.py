from django import forms
from .models import Product
from django_ckeditor_5.widgets import CKEditor5Widget

class ProductForm(forms.ModelForm):
    description = forms.CharField(widget=CKEditor5Widget(config_name='default'))
    class Meta:
        model = Product
        fields = ['name', 'image', 'price', 'description', 'category']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'hidden', 'id': 'id_image'}),
            'price': forms.NumberInput(attrs={'class': 'form-control rounded-r'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
        }
