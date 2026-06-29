from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_audio, name='upload_audio'),
    path('records/', views.view_records, name='view_records'),
    path('delete/<int:id>/', views.delete_record, name='delete_record'),
]