from django.urls import path
from .views import *
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)
urlpatterns = [
    path('token/', MytokenManager.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', register.as_view(),name='register'),
    path('me/', current_user,name='me'),
    path('allUsers/', getAllUsers,name='allUsers'),
    path('me/update/', update_user,name='update-user'),
    path('update-password/', change_password,name='update-user'),
    path('forget_password/', forgot_password,name='forget-password'),
    path('reset_password/<str:token>', reset_password, name="reset_password"),
]
 