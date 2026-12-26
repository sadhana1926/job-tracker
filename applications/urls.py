from django.urls import path
from . import views

urlpatterns = [
    path('', views.application_list, name='application_list'),
    path('add/', views.application_create, name ='application_create'),
    path('<int:pk>/edit/', views.application_update, name ='application_update'),
    path('<int:pk>/delete/', views.application_delete, name ='application_delete'),
    path('signup/',views.signup, name = 'signup'),
    path('api/applications/',views.api_application_list, name = 'api_application_list'),
    path('api/applications/<int:pk>/', views.api_application_detail, name = 'api_application_detail')
]