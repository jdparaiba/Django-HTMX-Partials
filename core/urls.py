from django.urls import path
from . import views

urlpatterns = [
    # Rota para a página completa inicial
    path('', views.home, name='home'),

    # Rota DEDICADA para a interação de clique (partial)
    path('partial/contador/', views.partial_contador, name='partial_contador'),

    # Rota DEDICADA para a interação de campo (partial)
    path('partial/feedback/', views.partial_feedback, name='partial_feedback'),
]