

from django.db import models

from invitation.choices import AttendingTextChoices

class WeddingGuest(models.Model):

    full_name = models.CharField(
        max_length=50,
    )

    attending = models.CharField(
        blank=False,
        null=True,
        choices=AttendingTextChoices.choices,
    )

    dietary_restrictions = models.TextField(
        blank=True,
        default='',
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']