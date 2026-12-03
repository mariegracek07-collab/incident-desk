from django import forms
from .models import Incident

class IncidentForm(forms.ModelForm):
    class Meta:
        model = Incident
        # Ownership is never accepted from the browser.
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Un titre court et explicite", "autofocus": True}),
            "description": forms.Textarea(attrs={"rows": 8, "placeholder": "Que s’est-il passé ? Utilisez uniquement des exemples fictifs."}),
        }
        help_texts = {
            "title": "De 3 à 150 caractères.",
            "description": "Obligatoire, jusqu’à 5 000 caractères. N’indiquez aucun mot de passe ni donnée personnelle.",
        }
