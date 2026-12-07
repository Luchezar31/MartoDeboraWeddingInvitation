from django.contrib import admin

from invitation.models import WeddingGuest


@admin.register(WeddingGuest)
class WeddingGuestAdmin(admin.ModelAdmin):
    pass

