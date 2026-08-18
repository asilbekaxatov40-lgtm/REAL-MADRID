from django.urls import path
from .views import *

urlpatterns = [
    path('posts/', PostListView.as_view(),name='postlar'),
    path('create/posts/', PostCreateView.as_view(),name='create_post'),  
    path('posts/update/<int:pk>/', PostUpdateView.as_view(),name='update'),
    path('posts/detail/<int:pk>/', DetailPostView.as_view(),name='detail_posts'),
]