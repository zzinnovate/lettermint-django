"""``lm_webhook_received``: sent for every verified webhook delivery, stored or not."""

from django.dispatch import Signal

lm_webhook_received = Signal()
