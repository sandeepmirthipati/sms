from django.urls import path

from .views import UserLoginView, landing_page, profile_redirect, user_logout

app_name = "users"

urlpatterns = [
    path("", landing_page, name="landing"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", user_logout, name="logout"),
    path("redirect/", profile_redirect, name="redirect"),
]
