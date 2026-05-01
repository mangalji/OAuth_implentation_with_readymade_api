from django.shortcuts import render

# Create your views here.
from dj_rest_auth.registration.views import SocialLoginView
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

class GoogleLogin(SocialLoginView):
	adapter_class = GoogleOAuth2Adapter

class ProfileView(APIView):
	permission_classes = [IsAuthenticated]

	def get(self,response):
		return Response({
			"email":request.user.email,
			"username": request.user.username,
			})
