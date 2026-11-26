from django.urls import path
from . import views

app_name = 'repository'

urlpatterns = [
    path('', views.research_list, name='research_list'),
    path('<int:pk>/', views.research_detail, name='research_detail'),
    path('submit/', views.submit_research, name='submit_research'),
]
