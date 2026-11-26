from django.urls import path
from . import views

app_name = 'education'

urlpatterns = [
    path('', views.resource_list, name='resource_list'),
    path('<int:pk>/', views.resource_detail, name='resource_detail'),
    path('submit/', views.submit_resource, name='submit_resource'),
]
