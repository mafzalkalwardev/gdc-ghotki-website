from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Govt Degree College Ghotki"
admin.site.site_title = "Govt Degree College Ghotki"
admin.site.index_title = "Website content"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("college.urls")),
]

# Only active when DEBUG is true. In production Nginx serves /media/.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = "college.views.page_not_found"
handler500 = "college.views.server_error"
