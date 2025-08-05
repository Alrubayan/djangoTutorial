from django.urls import path
from . import views

urlpatterns = [
    path('station/', views.showName, name='station')
]