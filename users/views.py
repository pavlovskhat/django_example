from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from users.forms import RegisterForm


def user_login(request):
    """
    user login
    :param request:
    :return:
    """
    return render(request, "login.html")


def authenticate_user(request):
    """
    user login
    :param request:
    :return:
    """
    username = request.POST['username']
    password = request.POST['password']
    user = authenticate(username=username, password=password)
    if user is None:
        return HttpResponseRedirect(reverse('content:index'))
    else:
        login(request, user)


def user_register(request):
    """
    user register
    :param request:
    :return:
    """
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        if password != password2:
            messages.error(request, "Passwords do not match.")
        else:
            new_user = User.objects.create_user(username=username, password=password)
            new_user.save()
            return HttpResponseRedirect(reverse('users:user_login'))
    return render(request, "register.html")


def logout_user(request):
    """
    user logout
    :param request:
    :return:
    """
    logout(request)
    return redirect('index')
