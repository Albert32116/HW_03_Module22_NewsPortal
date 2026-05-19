from celery import shared_task

from .models import Post
from .services import send_new_post_email, send_weekly_news


@shared_task
def notify_subscribers_task(post_id):
    post = Post.objects.get(pk=post_id)
    subscribers = set()

    for category in post.categories.all():
        subscribers.update(category.subscribers.all())

    send_new_post_email(post, subscribers)


@shared_task
def weekly_news_task():
    send_weekly_news()
