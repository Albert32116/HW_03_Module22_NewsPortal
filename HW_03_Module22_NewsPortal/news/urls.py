from django.urls import path

from .views import (
    NewsList, NewsSearch, CategoryNewsList, NewsDetail,
    NewsCreate, NewsUpdate, NewsDelete,
    upgrade_me, subscribe_category,
)

urlpatterns = [
    path('', NewsList.as_view(), name='news_list'),
    path('search/', NewsSearch.as_view(), name='news_search'),
    path('category/<int:pk>/', CategoryNewsList.as_view(), name='category_news'),
    path('category/<int:pk>/subscribe/', subscribe_category, name='subscribe_category'),
    path('create/', NewsCreate.as_view(), name='news_create'),
    path('upgrade/', upgrade_me, subscribe_category, name='upgrade'),
    path('<int:pk>/', NewsDetail.as_view(), name='news_detail'),
    path('<int:pk>/edit/', NewsUpdate.as_view(), name='news_update'),
    path('<int:pk>/delete/', NewsDelete.as_view(), name='news_delete'),
]
