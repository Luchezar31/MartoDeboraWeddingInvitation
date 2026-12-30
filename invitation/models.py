import secrets

from django.db import models

from invitation.choices import RsvpStatus


TOKEN_ALPHABET = 'abcdefghjkmnpqrstuvwxyz23456789'
TOKEN_LENGTH = 12


def generate_token():
    return ''.join(secrets.choice(TOKEN_ALPHABET) for i in range(TOKEN_LENGTH))


class WeddingGuest(models.Model):

    guest_name = models.CharField(
        max_length=100,
    )

    token = models.CharField(
        max_length=TOKEN_LENGTH,
        unique=True,
        editable=False,
        default=generate_token
    )  

    rsvp_status = models.CharField(
        max_length=20,
        choices=RsvpStatus.choices,
        default=RsvpStatus.PENDING,
    )

    created_at = models.DateTimeField(auto_now_add=True)


    confirmed_count = models.PositiveSmallIntegerField(null=True, blank=True)
    dietary_notes = models.TextField(blank=True, default='')
    accessed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-guest_name']

    def __str__(self):
        return self.guest_name
    