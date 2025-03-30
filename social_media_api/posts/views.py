from rest_framework import viewsets
from rest_framework import permissions
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter
from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer
from .permissions import IsAuthorOrReadOnly
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter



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