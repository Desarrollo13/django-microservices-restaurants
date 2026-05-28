from django.urls import path
from .views import RegisterView,MeView,UserDetailView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('me/', MeView.as_view()),
    path('user/<int:user_id>/', UserDetailView.as_view()),
    path('user/<int:user_id>/', UserDetailView.as_view()),
]