from django import forms

from .choices import AttendingTextChoices
from .models import WeddingGuest

class WeddingGuestForm(forms.ModelForm):
    attending = forms.ChoiceField(
        label='Ще присъствате ли?',
        choices=AttendingTextChoices.choices,
        widget=forms.RadioSelect,
    )


    def clean_full_name(self):

        full_name = ' '.join(self.cleaned_data.get('full_name').split())

        return full_name

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('attending') == AttendingTextChoices.NO and cleaned_data.get('dietary_restrictions'):
            cleaned_data['dietary_restrictions'] = ''
        return cleaned_data


    class Meta:
        model = WeddingGuest
        fields = ('full_name', 'attending', 'dietary_restrictions')
        labels = {
            'full_name': 'Вашето име',
            'dietary_restrictions': 'Хранителни предпочитания',
        }
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Име и фамилия',
            }),
            'dietary_restrictions': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Алергии, вегетарианство и др. (незадължително)'
            }),
        }

            