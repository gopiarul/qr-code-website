from django import forms

class QRCodeForm(forms.Form):
    Restaurant_Name= forms.CharField(
        max_length=20,
        label='Restaurant Name',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Enter Restaurant name'
        }))
    URL_Name=forms.URLField(
        max_length=200,
        label='Menu URl',
         widget=forms.URLInput(attrs={
            'class':'form-control',
            'placeholder':'Enter the URL of Online Menu'
        }))
        