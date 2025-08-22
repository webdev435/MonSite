import email
from email import message
from os import name
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(label= 'Nom Complet', max_length=100)
    email = forms.EmailField( label='Adresse E-mail')
    message = forms.CharField(label='Tapez votre Message', widget=forms.Textarea)