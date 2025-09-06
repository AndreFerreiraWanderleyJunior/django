from django.urls import path
from .import views

urlpatterns = [
    path('', views.pagina_externa, name='pagina'),
    path('barbearia/', views.barbearia, name='barbearia'),
]
