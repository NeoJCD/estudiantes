from django.urls import path
from .views import CrearEstudianteView

urlpatterns = [
    path('crear/', CrearEstudianteView.as_view()),
]