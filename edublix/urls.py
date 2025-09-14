from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(('core.urls', 'core'), namespace='core')),
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),
    path('', include(('courses.urls', 'courses'), namespace='courses')),
    path('challenges/', include(('challenges.urls', 'challenges'), namespace='challenges')),
    path('payments/', include(('payments.urls', 'payments'), namespace='payments')),
    path('dashboards/', include(('dashboards.urls', 'dashboards'), namespace='dashboards')),
    path('api/', include(('api.urls', 'api'), namespace='api')),
]
