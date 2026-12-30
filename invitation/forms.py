from django import forms

from .choices import RsvpStatus
from .models import WeddingGuest

MAX_GUESTS = 10

ANSWER_CHOICES = [c for c in RsvpStatus.choices if c[0] != RsvpStatus.PENDING]



class WeddingGuestForm(forms.ModelForm):
    rsvp_status  = forms.ChoiceField(
        label='Ще присъствате ли?',
        choices=ANSWER_CHOICES,
        widget=forms.RadioSelect,
        error_messages={'required':"Моля, изберете отговор."}

    )
    confirmed_count = forms.TypedChoiceField(
        label='Брой души',
        choices=[('', 'Изберете')] + [(i, str(i)) for i in range(1, MAX_GUESTS + 1)],
        coerce=int,
        empty_value=None,
        required=False,
    )

    def clean_full_name(self):

        full_name = ' '.join(self.cleaned_data.get('full_name').split())

        return full_name



    class Meta:
        model = WeddingGuest
        fields = ('rsvp_status','confirmed_count', 'dietary_notes')
        labels = {
            'dietary_notes': 'Хранителни предпочитания',
        }
        widgets = {
            'dietary_notes': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Алергии, вегетарианство и др. (незадължително)'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.rsvp_status == RsvpStatus.PENDING:
            self.initial['rsvp_status'] = None

    def clean(self):
        cleaned_data = super().clean()

        status = cleaned_data.get('rsvp_status')

        if status == RsvpStatus.YES and not cleaned_data.get('confirmed_count'):
            self.add_error('confirmed_count', 'Моля, изберете колко души ще присъствате.')

        if status == RsvpStatus.NO:
            cleaned_data['confirmed_count'] = None
            cleaned_data['dietary_notes'] = ''

        return cleaned_data

    