from django.contrib import admin
from django.urls import path
from restaurant import views


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),

    path("menu/", views.menu, name="menu"),

    path("about/", views.about, name="about"),

    path("gallery/", views.gallery, name="gallery"),

    path("reservation/", views.reservation, name="reservation"),

    path("reservation/success/", views.reservation_success, name="reservation_success"),
]

