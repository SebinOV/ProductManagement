from django import forms
from .models import Category,product


class Categoryform(forms.ModelForm):
    class Meta:
        model=Category
        fields='__all__'

class Productform(forms.ModelForm):
    class Meta:
        model=product
        fields='__all__'
