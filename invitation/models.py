

from django.db import models

from invitation.choices import AttendingTextChoices

class WeddingGuest(models.Model):

    full_name = models.CharField(
        max_length=25,
    )

    attending = models.BooleanField(
        blank=False,
        null=True,
        choices=AttendingTextChoices.choices,
        default=AttendingTextChoices.PENDING,
    )

    dietary_restrictions = models.TextField(
        blank=True,
        null=True
    )
   