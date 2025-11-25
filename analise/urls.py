from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dataset/', views.dataset, name='dataset'),
    path('escolher-analise/', views.escolher_analise, name='escolher_analise'),
    path('resultado-analise/', views.resultado_analise, name='resultado_analise'),
]
