"""
URL configuration for server project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf import settings
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/accounts/", include("accounts.urls")),
    path("api/media/", include("media_app.urls")),  # your media app
    path("api/profile/", include("profiles.urls")),  # your media app
    path("api/adminpanel/", include("adminpanel.urls")),  # admin endpoints
    path("api/modules/", include("modules.urls")),  # module endpoints
    path("api/events/", include("events.urls")),  # events endpoints
    path("api/feedback/", include("feedback.urls")),  # feedback endpoints
    path("api/services/", include("services.urls")),  # services endpoints
    path("api/query/", include("query.urls")),  # services endpoints
    path("api/content/", include("content_app.urls")),  # content editor endpoints
    path("api/piga/", include("piga.urls")),  # PIGA application endpoints
    path("api/curiosity/", include("curiosity.urls")),  # Curiosity Project application endpoints
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
