from django.urls import path
from .views import RegisterViewSets, LoginViewSet, LogoutView

urlpatterns = [
    path('register/', RegisterViewSets.as_view(), name='register'),
    path('login/', LoginViewSet.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
