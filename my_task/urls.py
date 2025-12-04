from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('add', views.add, name='add'),
    path('remove/<int:id>', views.remove, name='remove'),
    path('edit/<int:id>', views.edit, name='edit'),
    path('description/<int:id>', views.description, name='description'),
    path('completed', views.completed, name='completed'),
    path('pending', views.pending, name='pending')
]
