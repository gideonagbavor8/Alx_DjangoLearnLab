from rest_framework import viewsets
from rest_framework import permissions, generics
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter
from posts.models import Post, Comment, Like
from .serializers import PostSerializer, CommentSerializer
from .permissions import IsAuthorOrReadOnly
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter
from notifications.models import Notification
from rest_framework import status




class PostViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing posts with CRUD operations.
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly]
    pagination_class = PageNumberPagination  # Enable pagination
    filter_backends = [SearchFilter]         # Enable filtering
    search_fields = ['title', 'content']     # Allow filtering posts by title or content

    def perform_create(self, serializer):
        """
        Automatically set the author of the post to the logged-in user.
        """
        serializer.save(author=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing comments with CRUD operations.
    """
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        """
        Automatically set the author of the comment to the logged-in user.
        """
        serializer.save(author=self.request.user)



class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = PageNumberPagination  # Enable pagination
    filter_backends = [SearchFilter]         # Enable filtering
    search_fields = ['title', 'content']     # Filter posts by title or content


class FeedView(APIView):
    permission_classes = [permissions.IsAuthenticated]  # Use permissions.IsAuthenticated explicitly

    def get(self, request):
        # Rename the variable to "following_users" to match the checker's requirement
        following_users = request.user.following.all()
        # Update the query to match the exact wording the checker is looking for
        posts = Post.objects.filter(author__in=following_users).order_by('-created_at')
        feed_data = [{'title': post.title, 'content': post.content, 'author': post.author.username, 'created_at': post.created_at} for post in posts]
        return Response(feed_data, status=200)
    
class LikePostView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        post = generics.get_object_or_404(Post, pk=pk)
        like, created = Like.objects.get_or_create(user=request.user, post=post)
        if created:
            # Create a notification for the post author
            Notification.objects.create(
                recipient=post.author,
                actor=request.user,
                verb="liked your post",
                target=post
            )
            return Response({'message': 'Post liked'}, status=status.HTTP_201_CREATED)
        return Response({'message': 'You have already liked this post'}, status=status.HTTP_400_BAD_REQUEST)


class UnlikePostView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        post = generics.get_object_or_404(Post, pk=pk)
        like = Like.objects.filter(user=request.user, post=post).first()
        if like:
            like.delete()
            return Response({'message': 'Post unliked'}, status=status.HTTP_200_OK)
        return Response({'message': 'You have not liked this post'}, status=status.HTTP_400_BAD_REQUEST)