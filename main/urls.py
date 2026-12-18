from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/login/", views.admin_login, name="admin-login"),
    path("dashboard/logout/", views.admin_logout, name="admin-logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/<str:section>/", views.dashboard, name="dashboard"),
]
urlpatterns.append(path("media/<path:name>", views.media))  # database (hosted) or disk (local), with byte ranges
