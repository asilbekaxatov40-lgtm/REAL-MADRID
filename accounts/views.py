from django.shortcuts import render, redirect
from django.views import generic
from .forms import RegisterForm, ProfileForm
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from .models import Profile
from django.contrib.auth import logout
from django.contrib.auth.mixins import LoginRequiredMixin

class RegisterView(generic.CreateView):
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login')

class SignUpView(LoginView):
    template_name = 'accounts/login.html'
    success_url = reverse_lazy('postlar')


class ProfilesListView(LoginRequiredMixin, generic.ListView):
    model = Profile
    template_name = 'accounts/profile.html'
    context_object_name = 'profiles'
    login_url = 'login'

    def get_queryset(self):
        return Profile.objects.filter(user=self.request.user)
    
class ProfileUpdateView(generic.UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = 'accounts/update.html'
    success_url = reverse_lazy('profile')


def exit(request):
    logout(request)
    return redirect('login')