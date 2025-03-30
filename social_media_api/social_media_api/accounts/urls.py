from django.urls import path
from .views import RegisterView, LoginView
from .views import UserProfileView
from django.urls import path
from .views import FollowUserView, UnfollowUserView


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('follow/<int:user_id>/', FollowUserView.as_view(), name='follow-user'),
    path('unfollow/<int:user_id>/', UnfollowUserView.as_view(), name='unfollow-user')
]


urlpatterns += [
    path('profile/', UserProfileView.as_view(), name='profile'),
]


urlpatterns += [
    path('follow/<int:user_id>/', FollowUserView.as_view(), name='follow_user'),
    path('unfollow/<int:user_id>/', UnfollowUserView.as_view(), name='unfollow_user'),
]
