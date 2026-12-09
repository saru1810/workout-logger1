from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import login_view, home_view, register_view, create_profile_view

urlpatterns = [
    path('', home_view, name='home'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('add-workout/', views.add_workout_view, name='add_workout'),
    path('edit-workout/<int:workout_id>/', views.edit_workout_view, name='edit_workout'),
    path('delete-workout/<int:id>/', views.delete_workout_view, name='delete_workout'),
    path('users/', views.users_list_view, name='users_list'),
    path('create-profile/', create_profile_view, name='create_profile'),
    path('profile/', views.view_profile, name='profile'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('edit-profile/', views.edit_profile_view, name='edit_profile'),



]
