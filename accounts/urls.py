from django.urls import path
from .views import RegisterView, register_page

urlpatterns = [
    path('register/', RegisterView.as_view()),        # API
    path('register-ui/', register_page),               # UI
]
