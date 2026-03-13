from django.urls import path

from . import views
from debug_toolbar.toolbar import debug_toolbar_urls

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('add-random-data/', views.add_random_data, name='add_random_data'),
]+ debug_toolbar_urls()
