from django.urls import path
from .views import view_incidents

urlpatterns = [
    path('', view_incidents, name='view_incidents'),
]