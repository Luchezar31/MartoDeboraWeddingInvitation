

from django import forms

from invitation.models import WeddingGuest


from django import forms
from .models import WeddingGuest

class WeddingGuestForm(forms.ModelForm):
    class Meta:
        model = WeddingGuest
        fields = ('full_name', 'attending', 'dietary_restrictions')
        labels = {
            'full_name': 'Вашето име',
            'attending': 'Ще присъствате ли?',
            'dietary_restrictions': 'Хранителни предпочитания',
        }
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Име и фамилия'
            }),
            'attending': forms.Select(),
            'dietary_restrictions': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Алергии, вегетарианство и др. (незадължително)'
            }),
        }

            