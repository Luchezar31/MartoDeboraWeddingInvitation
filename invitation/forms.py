from django import forms

from .choices import AttendingTextChoices
from .models import WeddingGuest

class WeddingGuestForm(forms.ModelForm):
    attending = forms.ChoiceField(
        label='Ще присъствате ли?',
        choices=AttendingTextChoices.choices,
        widget=forms.RadioSelect,
    )


    class Meta:
        model = WeddingGuest
        fields = ('full_name', 'attending', 'dietary_restrictions')
        labels = {
            'full_name': 'Вашето име',

            'dietary_restrictions': 'Хранителни предпочитания',
        }
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Име и фамилия'
            }),
            'dietary_restrictions': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Алергии, вегетарианство и др. (незадължително)'
            }),
        }

            