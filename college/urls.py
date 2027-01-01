from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("academics/", views.academics, name="academics"),
    path("faculty/", views.faculty, name="faculty"),
    path("notices/", views.notices, name="notices"),
    path("notices/<int:pk>/", views.notice_detail, name="notice_detail"),
    path("events/", views.events, name="events"),
    path("results/", views.results, name="results"),
    path("downloads/", views.downloads, name="downloads"),
    path("gallery/", views.gallery, name="gallery"),
    path("gallery/<int:pk>/", views.album, name="album"),
    path("contact/", views.contact, name="contact"),
    path("sitemap.xml", views.sitemap, name="sitemap"),
    path("robots.txt", views.robots, name="robots"),
    path("llms.txt", views.llms, name="llms"),
]
