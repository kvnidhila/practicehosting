
from django.urls import path
from . import views
urlpatterns = [
    path('',views.home),
    path('create/',views.create,name='create'),
    path('read/', views.read, name='read'),
    path('delete/<pk>',views.delete,name='delete'),
    path('edit/<pk>',views.edit,name='edit'),
                       ]