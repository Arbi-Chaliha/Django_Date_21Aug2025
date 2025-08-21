from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Point the root URL to your application's URLs
    path('', include('troubleshooter_app.urls')),
]