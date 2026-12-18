from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [path("admin/", admin.site.urls), path("", include("main.urls"))]
# /media/ is served by main.views.media (supports byte ranges, needed for seeking in songs)
