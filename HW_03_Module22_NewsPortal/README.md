# HW_03_Module22_NewsPortal

Продолжение проекта News Portal для модуля 22 «Работа с асинхронными задачами через Celery».

## Что сделано

- Подключён Celery.
- Подключён Redis как брокер сообщений и backend результатов.
- Добавлен файл `NewsPaper/celery.py`.
- В `NewsPaper/__init__.py` подключено Celery-приложение.
- Создан файл `news/tasks.py` с асинхронными задачами.
- Рассылка уведомлений подписчикам после создания новости вынесена в Celery task.
- Сигнал `m2m_changed` после добавления категории к публикации ставит задачу в очередь через `.delay()`.
- Еженедельная рассылка новых публикаций добавлена в расписание Celery Beat.
- Рассылка выполняется каждый понедельник в 8:00 утра.
- Сохранён функционал прошлого модуля: подписки на категории, приветственное письмо при регистрации, HTML-письма.

## Запуск проекта

```bash
python -m venv venv
venv\scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Запуск Redis

Redis должен быть установлен и запущен.

Проверка:

```bash
redis-cli ping
```

Ожидаемый ответ:

```text
PONG
```

## Запуск Celery worker

В отдельном терминале:

```bash
celery -A NewsPaper worker -l INFO
```

На Windows с Python 3.10+ лучше запускать так:

```bash
celery -A NewsPaper worker -l INFO --pool=solo
```

## Запуск периодических задач

Для еженедельной рассылки нужен Celery Beat.

Linux/macOS можно запустить worker вместе с beat:

```bash
celery -A NewsPaper worker -l INFO -B
```

На Windows лучше открыть отдельный терминал и запустить:

```bash
celery -A NewsPaper beat -l INFO
```

То есть обычно нужно три терминала:

1. Django server:

```bash
python manage.py runserver
```

2. Celery worker:

```bash
celery -A NewsPaper worker -l INFO --pool=solo
```

3. Celery beat:

```bash
celery -A NewsPaper beat -l INFO
```

## Важные настройки

В `settings.py` добавлены настройки:

```python
CELERY_BROKER_URL = 'redis://localhost:6379'
CELERY_RESULT_BACKEND = 'redis://localhost:6379'
CELERY_ACCEPT_CONTENT = ['application/json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
```

## Где находятся задачи

Файл:

```text
news/tasks.py
```

В нём есть задачи:

- `notify_subscribers_task` — отправка уведомлений подписчикам после создания публикации;
- `weekly_news_task` — еженедельная рассылка новых публикаций.

## Расписание

Файл:

```text
NewsPaper/celery.py
```

Расписание:

```python
app.conf.beat_schedule = {
    'send_weekly_news_every_monday_8am': {
        'task': 'news.tasks.weekly_news_task',
        'schedule': crontab(hour=8, minute=0, day_of_week='monday'),
    },
}
```

## Почта

По умолчанию письма выводятся в консоль, чтобы проект запускался без личных паролей.

Для реальной отправки через Yandex нужно создать `.env` по примеру `.env.example` и указать данные почты.

## Проверка логики

1. Зарегистрировать пользователя.
2. Подписать пользователя на категорию.
3. Создать публикацию в этой категории.
4. Убедиться, что в Celery worker появилась задача `notify_subscribers_task`.
5. Убедиться, что письмо появилось в консоли или ушло на email.
6. Запустить Celery Beat и проверить наличие задачи `weekly_news_task` в расписании.

## Итоговое задание модуля 22

Требования задания закрыты:

- Redis используется как брокер сообщений.
- Celery подключён к Django.
- Уведомления подписчикам после создания новости выполняются через Celery task.
- Еженедельная рассылка настроена через Celery Beat на понедельник 8:00.
