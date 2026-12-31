try:
    from django.conf.urls import url
except ImportError as e:
    from django.urls import re_path as url

from .views import cloak, uncloak, login

urlpatterns = [
    url(r'^cloak$', cloak, name="cloak"),
    url(r'^cloak/(?P<pk>.+)$', cloak, name="cloak"),
    url(r'^uncloak$', uncloak, name="uncloak"),
    url(r'^login/(?P<signature>.*)$', login),
]
