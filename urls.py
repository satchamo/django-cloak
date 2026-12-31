from django.http import HttpResponse
try:
    from django.conf.urls import include, url
except ImportError as e:
    from django.urls import include, re_path as url

urlpatterns = [
    # we just need a dummy view to do something
    url(r'^cloak/', include('cloak.urls'))
]
