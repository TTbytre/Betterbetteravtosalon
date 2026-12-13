from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list, name='car_list'),
    path('games/', views.winter_games, name='winter_games'),
    path('car/<int:pk>/', views.car_detail, name='car_detail'),
    path('car/new/', views.car_create, name='car_create'),
    path('car/<int:pk>/edit/', views.car_update, name='car_update'),
    path('car/<int:pk>/delete/', views.car_delete, name='car_delete'),
    path('login/', views.SalonLoginView.as_view(), name='login'),
    path('logout/', views.SalonLogoutView.as_view(), name='logout'),
    path('register/', views.register_view, name='register'),
]