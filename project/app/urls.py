from django.urls import path
from .views import words


urlpatterns = [
    path('words/', words, name='words'),

]