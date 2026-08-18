from django.shortcuts import render
from django.views import generic
from .form import PostForm
from .models import Post
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

class PostListView(LoginRequiredMixin, generic.ListView):
    model = Post
    template_name = 'posts/post_list.html'
    context_object_name = 'posts'
    login_url = 'login'

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)
    
class PostCreateView(LoginRequiredMixin, generic.CreateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_create.html'
    success_url = reverse_lazy('postlar')
    login_url = 'login'


    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
class PostUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_update.html'
    success_url = reverse_lazy('postlar')
    login_url = 'login'

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    

class DetailPostView(LoginRequiredMixin, generic.DetailView):
    model = Post
    template_name = 'posts/posts.html'
    context_object_name = 'post'
    login_url = 'login'

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)