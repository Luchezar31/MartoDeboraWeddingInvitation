from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import render
from django.urls import reverse
from django.utils.cache import add_never_cache_headers
from django.views.generic import UpdateView

from invitation.choices import RsvpStatus
from invitation.context import GALLERY_PHOTOS, PROGRAM_EVENTS
from invitation.forms import WeddingGuestForm
from invitation.services import (
    get_guest_by_token,
    is_preview_request,
    is_rate_limited,
    mark_accessed,
    register_failed_attempt,
)

NO_INDEX = 'noindex, nofollow'


class InvitationView(UpdateView):
    template_name = 'invitation.html'
    form_class = WeddingGuestForm
    events = PROGRAM_EVENTS
    images = GALLERY_PHOTOS
    context_object_name = 'guest'

    def dispatch(self, request, *args, **kwargs):

        response = self._guarded_dispatch(request,*args,**kwargs)
        response['X-Robots-Tag'] = NO_INDEX
        add_never_cache_headers(response)

        return response 


    def _guarded_dispatch(self,request,*args,**kwargs):
        if is_rate_limited(request):
            return self._denied(request,429)

        self.guest = get_guest_by_token(kwargs.get('token'))

        if self.guest is None:
            register_failed_attempt(request)
            return self._denied(request,404)
        if request.method == 'GET' and not is_preview_request(request):
            mark_accessed(self.guest)

        return super().dispatch(request,*args,**kwargs)

    
    @staticmethod
    def _denied(request,status):
        return render(request,'denied.html',{'rate_limited':status == 429},status=status)

    def get_object(self,queryset=None):
        return self.guest




    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        answered = self.object.rsvp_status != RsvpStatus.PENDING
        if self.object.attendees.filter(is_attending=None).exists():
            answered = False
        editing = self.request.GET.get('edit') == '1'
        context['events'] = PROGRAM_EVENTS
        context['photos'] = GALLERY_PHOTOS
        context['show_form'] = (not answered) or editing or bool(context['form'].errors)
        return context

    def get_success_url(self):
        return f"{reverse('invitation', kwargs={'token': self.object.token})}#rsvp"
    