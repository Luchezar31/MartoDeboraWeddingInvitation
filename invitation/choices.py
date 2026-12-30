from django.db import models


class RsvpStatus(models.TextChoices):
    PENDING = 'PENDING', 'Чака отговор'
    YES = 'YES', 'С удоволствие ще присъствам'
    NO = 'NO', 'За съжаление няма да мога'
    

