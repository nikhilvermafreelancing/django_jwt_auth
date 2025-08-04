from django.urls import path
from .views import UserView

urlpatterns = [
    path('user-list', UserView.as_view({'get': 'get_user_list'}))
]
