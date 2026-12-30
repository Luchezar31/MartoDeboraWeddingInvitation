from django.core.cache import cache
from django.utils import timezone

from invitation.models import WeddingGuest

MAX_FAILED_ATTEMPTS = 10
BLOCK_SECONDS = 15*60

PREVIEW_BOT_MARKERS = (
    'facebookexternalhit', 'facebot', 'instagram', 'whatsapp', 'viber',
    'telegrambot', 'twitterbot', 'slackbot', 'linkedinbot', 'bot', 'crawler', 'spider',
)


def _cache_key(request):
    return f'invite-fails:{request.META.get("REMOTE_ADDR", "unknown")}'


def is_rate_limited(request):
    return cache.get(_cache_key(request), 0) >= MAX_FAILED_ATTEMPTS

def register_failed_attempt(request):
    key = _cache_key(request)
    cache.add(key, 0, BLOCK_SECONDS)
    try:
        cache.incr(key)
    except ValueError:  
        cache.set(key, 1, BLOCK_SECONDS)


def get_guest_by_token(token):
    if not token:
        return None
    return WeddingGuest.objects.filter(token=token.lower()).first()


def is_preview_request(request):
    user_agent = request.META.get('HTTP_USER_AGENT', '').lower()
    return any(marker in user_agent for marker in PREVIEW_BOT_MARKERS)


def mark_accessed(guest):
    guest.accessed_at = timezone.now()
    guest.save(update_fields=['accessed_at'])