from django.urls import reverse_lazy
from django.views.generic import CreateView

from invitation.forms import WeddingGuestForm


class WeddingInvitationPage(CreateView):
    template_name = 'invitation.html'
    form_class = WeddingGuestForm
    success_url = reverse_lazy('invitation')