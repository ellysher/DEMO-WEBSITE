from django import forms
from .models import Project, ProjectImage
from django_ckeditor_5.widgets import CKEditor5Widget

class ProjectForm(forms.ModelForm):
    description = forms.CharField(widget=CKEditor5Widget(config_name='default'))
    class Meta:
        model = Project
        fields = ['title', 'description', 'status']

class ProjectImageForm(forms.ModelForm):
    class Meta:
        model = ProjectImage
        fields = ['image']
