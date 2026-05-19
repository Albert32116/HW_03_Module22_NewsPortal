from django.db.models.signals import m2m_changed
from django.dispatch import receiver

from .models import Post
from .tasks import notify_subscribers_task


@receiver(m2m_changed, sender=Post.categories.through)
def notify_subscribers_about_new_post(sender, instance, action, pk_set, **kwargs):
    if action != 'post_add' or not pk_set:
        return

    notify_subscribers_task.delay(instance.pk)
