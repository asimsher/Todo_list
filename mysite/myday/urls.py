from .views import *
from django.urls import path

urlpatterns = [
    path('user/', UserProfileViewSet.as_view({'get': 'list', 'post': 'create'}), name='user-list'),
    path('user/<int:pk>/', UserProfileViewSet.as_view({'get': 'retrieve', 'put': 'update',
                                                       'delete': 'destroy'}), name='user-detail'),

    path('task/', TaskListViewSet.as_view({'get': 'list', 'post': 'create'}), name='task-list'),
    path('task/<int:pk>/', TaskDetailViewSet.as_view({'get': 'retrieve', 'put': 'update',
                                                      'delete': 'destroy'}), name='task-detail'),

    path('history/', MyHistoryListViewSet.as_view({'get': 'list', 'post': 'create'}), name='my_history-list'),
    path('history/<int:pk>/', MyHistoryDetailViewSet.as_view({'get': 'retrieve', 'put': 'update',
                                                     'delete': 'destroy'}), name='task-detail'),
    path('favorite/', MyFavoriteListViewSet.as_view({'get': 'list', 'post': 'create'}), name='my_history-list'),
    path('favorite/<int:pk>/', MyFavoriteDetailViewSet.as_view({'get': 'retrieve', 'put': 'update',
                                                      'delete': 'destroy'}), name='task-detail'),
]
