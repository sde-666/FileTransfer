from django.urls import path
from .views import file_transfer

urlpatterns = [
    path('', file_transfer, name='file_transfer'),
]
