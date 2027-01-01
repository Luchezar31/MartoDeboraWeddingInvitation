from django import forms
from django.db import transaction

from .choices import RsvpStatus
from .models import WeddingGuest

CHILDREN_GUESTS = 5

ANSWER_CHOICES = [c for c in RsvpStatus.choices if c[0] != RsvpStatus.PENDING]



class WeddingGuestForm(forms.ModelForm):
    rsvp_status  = forms.ChoiceField(
        label='Ще присъствате ли?',
        choices=ANSWER_CHOICES,
        widget=forms.RadioSelect,
        error_messages={'required':"Моля, изберете отговор."}

    )
    children_guests = forms.TypedChoiceField(
        label='Деца',
        choices=[('', 'Изберете')] + [(i, str(i)) for i in range(1, CHILDREN_GUESTS + 1)],
        coerce=int,
        empty_value=None,
        required=False,
    )



    class Meta:
        model = WeddingGuest
        fields = ('rsvp_status','children_guests', 'dietary_notes')
        labels = {
            'dietary_notes': 'Хранителни предпочитания'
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

        self.attendees = list(self.instance.attendees.all())

        if self.attendees:
            self.fields['attending']=forms.MultipleChoiceField(
                label='Кой ще присъства',
                choices=[(str(a.pk),a.name) for a in self.attendees],
                widget=forms.CheckboxSelectMultiple,
                required=False,
                initial=[str(a.pk) for a in self.attendees if a.is_attending]
            )
            self.order_fields(['rsvp_status','attending','children_guests','dietary_notes'])


    def clean(self):
        cleaned_data = super().clean()

        status = cleaned_data.get('rsvp_status')

        if self.attendees and status == RsvpStatus.YES and not cleaned_data.get('attending'):
            self.add_error('attending', 'Моля, отбележете кой ще присъства.')

        if status == RsvpStatus.NO:
            cleaned_data['children_guests'] = None
            cleaned_data['dietary_notes'] = ''

        return cleaned_data
    @transaction.atomic
    def save(self,commit=True):
        if not self.attendees:
            return super().save(commit)

        attending = set()

        if self.cleaned_data['rsvp_status'] == RsvpStatus.YES:
            attending = set(self.cleaned_data['attending'])

        children_count = self.cleaned_data['children_guests'] or 0
        total_guests = len(attending) + children_count
        self.instance.total_guests = total_guests
        guest = super().save(commit=True)

        for attendee in self.attendees:
            attendee.is_attending = str(attendee.pk) in attending
            attendee.save(update_fields=['is_attending'])
        return guest


