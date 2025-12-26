from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from hospital.views import home, department_doctors

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),

    path('department/<int:dept_id>/', department_doctors, name='department_doctors'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
