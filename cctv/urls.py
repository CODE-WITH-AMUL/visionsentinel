
from django.contrib import admin
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
        # Include your authentication routes
    path('api/auth/', include('accounts.urls')),  
]
