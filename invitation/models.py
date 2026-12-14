import uuid

from django.db import models

from invitation.choices import AttendingTextChoices

class WeddingGuest(models.Model):

    full_name = models.CharField(
        max_length=10,
    )

    attending = models.CharField(
        blank=True,
        choices=AttendingTextChoices.choices,
        max_length=5,
    )
    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    dietary_restrictions = models.TextField(
        blank=True,
        default='',
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']