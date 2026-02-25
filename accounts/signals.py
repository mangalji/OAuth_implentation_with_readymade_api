from django.db.utils import OperationalError
from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp
from django.conf import settings

def create_google_social_app():
	try:
		site = Site.objects.get(id=settings.SITE_ID)

		if not SocialApp.objects.filter(provider="google").exists():
			app = SocialApp.objects.create(
				provider="google",
				name="Google",
				client_id = settings.SOCIALACCOUNT_PROVIDERS["google"]["APP"]["client_id"],
				secret = settings.SOCIALACCOUNT_PROVIDERS["google"]["APP"]["secret"],
				)
			app.sites.add(site)
	except OperationalError:
		pass