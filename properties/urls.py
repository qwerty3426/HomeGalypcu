from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'), 
    path('property/<int:pk>/', views.property_detail, name='detail'),
    path('book/<int:apt_id>/', views.book_apartment, name='book_apartment'),
    
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    # Нові робочі кнопки меню
    path('profile/', views.profile, name='profile'),
    path('office/', views.office, name='office'),
    path('support/', views.support_view, name='support'),
    path('commerce/', views.commerce_view, name='commerce'),
    path('about/', views.about_view, name='about'),
]