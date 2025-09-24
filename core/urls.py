from django.urls import path, include

from . import views
urlpatterns = [
    path('base', views.base, name='base'),
    path('get_quote', views.get_quote, name='get_quote'),
    path('', views.homepage, name='homepage'),
    path('homepage', views.homepage, name='homepage'),
    path('terms_of_service', views.terms_of_service, name='terms_of_service'),
    path('privacy_policy', views.privacy_policy, name='privacy_policy'),
    path('our_team', views.our_team, name='our_team'),
    path('return_policy', views.return_policy, name='return_policy'),


]

