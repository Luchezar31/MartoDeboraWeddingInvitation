from django.contrib import admin

from invitation.models import WeddingGuest


@admin.register(WeddingGuest)
class WeddingGuestAdmin(admin.ModelAdmin):
    list_display = ('guest_name','token','rsvp_status','confirmed_count','accessed_at')
    list_filter = ('rsvp_status',)
    search_fields = ('guest_names',)
    readonly_fields = ('token','accessed_at','created_at')


