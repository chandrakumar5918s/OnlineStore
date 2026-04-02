from accounts.views import (
    signup_view,
    index,
    login_view,
    hello,
    sampleapi,
    image_display,
    image_download,
    token_login_view,
)
from django.urls import path

urlpatterns = [
    # home page url setting
    path("", index, name="index"),
    path("signup/", signup_view, name="signup"),
    path("login/", login_view, name="login"),
    path("http/", hello, name="httpapi"),
    path("api/", sampleapi, name="api"),
    path("image/", image_display, name="image"),
    path("download/", image_download, name="download"),
    path("token-login/", token_login_view, name="token_login"),
]
