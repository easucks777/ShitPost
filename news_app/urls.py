from django.urls import path
from . import views

urlpatterns = [
    path('', views.news_page, name='news_page'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'), # Ссылка на новость
    path('suggest/', views.suggest_news, name='suggest_news'),
    path('about/', views.about_page, name='about_page'),
]