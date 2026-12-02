from django.http import HttpResponse
from django.urls import path

urlpatterns = [path("", lambda r: HttpResponse("Hello depuis Django sur ma PaaS privee !"))]
