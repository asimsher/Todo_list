from django.shortcuts import render
from .serializers import *
from rest_framework import viewsets
from rest_framework import permissions
from .permissions import MethodCheck
from .filters import TaskFilters
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.filters import SearchFilter


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


class TaskListViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskListSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = TaskFilters
    search_fields = ['title']


class TaskDetailViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, MethodCheck]


class MyHistoryListViewSet(viewsets.ModelViewSet):
    queryset = MyHistory.objects.all()
    serializer_class = MyHistoryListSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class MyHistoryDetailViewSet(viewsets.ModelViewSet):
    queryset = MyHistory.objects.all()
    serializer_class = MyHistoryDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class MyFavoriteListViewSet(viewsets.ModelViewSet):
    queryset = MyFavorite.objects.all()
    serializer_class = MyFavoriteListSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class MyFavoriteDetailViewSet(viewsets.ModelViewSet):
    queryset = MyFavorite.objects.all()
    serializer_class = MyFavoriteDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]