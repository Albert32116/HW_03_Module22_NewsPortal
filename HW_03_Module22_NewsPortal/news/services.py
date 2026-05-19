from datetime import timedelta

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone

from .models import Category, Post


def get_post_url(post):
    return f'{settings.SITE_URL}{reverse("news_detail", args=[post.id])}' if hasattr(settings, 'SITE_URL') else reverse('news_detail', args=[post.id])


def send_new_post_email(post, subscribers):
    for user in subscribers:
        if not user.email:
            continue

        html_content = render_to_string(
            'news/email/new_post.html',
            {
                'post': post,
                'user': user,
                'post_url': get_post_url(post),
            },
        )

        msg = EmailMultiAlternatives(
            subject=post.title,
            body=(
                f'Здравствуй, {user.username}. '
                f'Новая статья в твоём любимом разделе!\n'
                f'{get_post_url(post)}'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[user.email],
        )
        msg.attach_alternative(html_content, 'text/html')
        msg.send()


def send_weekly_news():
    last_week = timezone.now() - timedelta(days=7)
    categories = Category.objects.all()

    for category in categories:
        posts = Post.objects.filter(
            categories=category,
            created_at__gte=last_week,
        ).distinct().order_by('-created_at')

        if not posts.exists():
            continue

        for user in category.subscribers.all():
            if not user.email:
                continue

            html_content = render_to_string(
                'news/email/weekly_posts.html',
                {
                    'user': user,
                    'category': category,
                    'posts': posts,
                },
            )

            msg = EmailMultiAlternatives(
                subject=f'Новые статьи за неделю в разделе {category.name}',
                body=f'Здравствуй, {user.username}! Новые статьи за неделю в разделе {category.name}.',
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[user.email],
            )
            msg.attach_alternative(html_content, 'text/html')
            msg.send()
