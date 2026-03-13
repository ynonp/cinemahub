from django.urls import path

from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('add-random-data/', views.add_random_data, name='add_random_data'),
]
