from .views import (UserProfileListAPIView,UserProfileDetailAPIView,FollowViewSet,HashtagViewSet,PostListAPIView,PostDetailAPIView,
                    ContentViewSet,PostLikeViewSet,CommentListAPIView,CommentDetailAPIView,CommentLikeViewSet,
                    SavePostViewSet,SavePostItemViewSet,StoriesListAPIView,StoriesDetailAPIView,RegisterView,LoginView,
                    LogoutView)
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r'follow/',FollowViewSet)
router.register(r'hashtag/',HashtagViewSet)
router.register(r'content/',ContentViewSet)
router.register(r'post_like/',PostLikeViewSet)
router.register(r'comment_like/',CommentLikeViewSet)
router.register(r'save_post/',SavePostViewSet)
router.register(r'save_post_item/',SavePostItemViewSet)


urlpatterns = [
    path('',include(router.urls)),
    path('users/',UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('post/',PostListAPIView.as_view(), name='post_list'),
    path('post/<int:pk>/',PostDetailAPIView.as_view(), name='post_detail'),
    path('comment/',CommentListAPIView.as_view(),name='comment_list'),
    path('comment/<int:pk>/',CommentDetailAPIView.as_view(),name='comment_detail'),
    path('stories/',StoriesListAPIView.as_view(), name='stories_list'),
    path('stories/<int:pk>/',StoriesDetailAPIView.as_view(), name='stories_detail'),
    path('register/',RegisterView.as_view(),name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout')


]
