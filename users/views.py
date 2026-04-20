from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render

from .forms import LoginForm
from .models import User


class UserLoginView(LoginView):
    template_name = "registration/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return "/"


def user_logout(request):
    logout(request)
    return redirect("users:login")


@login_required
def profile_redirect(request):
    if request.user.role == User.Role.ADMIN:
        return redirect("dashboard:admin-dashboard")
    if request.user.role == User.Role.FACULTY:
        return redirect("dashboard:faculty-dashboard")
    return redirect("dashboard:student-dashboard")


def landing_page(request):
    if request.user.is_authenticated:
        return redirect("dashboard:home")
    return render(request, "users/landing.html")

# Create your views here.
