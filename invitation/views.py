from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse
from django.views.generic import CreateView

from invitation.context import PROGRAM_EVENTS
from invitation.forms import WeddingGuestForm



class WeddingInvitationPage(SuccessMessageMixin,CreateView):
    template_name = 'invitation.html'
    form_class = WeddingGuestForm
    events = PROGRAM_EVENTS
    success_message = 'Благодаря ви, отговора ви беше записан успешно!'

    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        context['events'] = self.events

        return context

    def get_success_url(self):
        return f"{reverse('invitation')}#rsvp"

    