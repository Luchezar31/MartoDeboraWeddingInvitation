from django.contrib import admin

from invitation.models import WeddingGuest, Attendee


class AttendeeInline(admin.TabularInline):
    model = Attendee
    extra = 2



@admin.register(WeddingGuest)
class WeddingGuestAdmin(admin.ModelAdmin):
    inlines = (AttendeeInline,)
    list_display = ('guest_name','token','rsvp_status','total_guests','children_guests','accessed_at')
    list_filter = ('rsvp_status',)
    search_fields = ('guest_name',)
    readonly_fields = ('token','accessed_at','created_at')


