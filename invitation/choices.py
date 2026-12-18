from django.db import models


class RsvpStatus(models.TextChoices):
    YES = 'YES', 'С удоволствие ще присъствам'
    NO = 'NO', 'За съжаление няма да мога'
    PENDING = 'PENDING', 'Чака отговор'

