from django.shortcuts import render

# Create your views here.
from dj_rest_auth.registration.views import SocialLoginView
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter

class GoogleLogin(SocialLoginView):
	adapter_class = GoogleOAuth2Adapter