from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User

class InscriptionForm(UserCreationForm):
    email = forms.EmailField(label='Adresse e-mail', required=True) # Déclarer le champ

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2'] # L'inclure dans les champs