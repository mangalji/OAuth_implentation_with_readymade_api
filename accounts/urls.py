from django.urls import path
from .views import GoogleLogin, ProfileView

urlpatterns = [
		path("google/",GoogleLogin.as_view(),name="google-login"),
		path("profile/",ProfileView.as_view(),name="profile")
]