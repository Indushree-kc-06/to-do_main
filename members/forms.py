from django import forms
from .models import members

class SignupForm(forms.ModelForm):
    class Meta:
        model = members
        fields = ['firstname', 'lastname', 'email', 'mobile', 'username', 'password']