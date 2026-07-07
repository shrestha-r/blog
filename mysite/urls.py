from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from . import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),

    # Wagtail admin
    path('cms/', include('wagtail.admin.urls')),

    # Wagtail pages
    path('pages/', include('wagtail.urls')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)