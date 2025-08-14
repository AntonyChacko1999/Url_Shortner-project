from django import forms
from work.models import ShortUrl

class URLForm(forms.ModelForm):
    class Meta:
        model = ShortUrl
        fields = ['original_url']
        widgets = {
            'original_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter long URL',
                'required': True
            })
        }