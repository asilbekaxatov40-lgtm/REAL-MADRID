from django.urls import path
from .views import *

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', SignUpView.as_view(), name='login'),
    path('', ProfilesListView.as_view(), name='profile'),
    path('profile/update/<int:pk>/', ProfileUpdateView.as_view(), name='update'),
    path('exit/', exit, name='logout')
]
