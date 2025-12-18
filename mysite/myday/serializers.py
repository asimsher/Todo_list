from .models import *
from rest_framework import serializers



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['user_name']


class TaskListSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    created = serializers.DateTimeField(format('%d-%m-%Y-%H-%M'))

    class Meta:
        model = Task
        fields = ['id', 'user', 'title', 'created']


class TaskDetailSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    created = serializers.DateTimeField(format('%d-%m-%Y-%H-%M'))

    class Meta:
        model = Task
        fields = ['id', 'user', 'title', 'description', 'completed', 'history_theme', 'my_favorite_theme',
                  'created']


class MyHistoryListSerializer(serializers.ModelSerializer):
    user_name = UserProfileSerializer(read_only=True)
    history = TaskListSerializer(read_only=True)
    task = TaskListSerializer(read_only=True)

    class Meta:
        model = MyHistory
        fields = ['id', 'task', 'user_name', 'history']


class MyHistoryDetailSerializer(serializers.ModelSerializer):
    history = TaskListSerializer(read_only=True)
    user_name = UserProfileSerializer(read_only=True)
    task = TaskListSerializer(read_only=True)

    class Meta:
        model = MyHistory
        fields = ['id', 'task', 'user_name', 'history', 'all_history']


class MyFavoriteListSerializer(serializers.ModelSerializer):
    user_name = UserProfileSerializer(read_only=True)
    favorite = TaskListSerializer(read_only=True)
    task = TaskListSerializer(read_only=True)

    class Meta:
        model = MyFavorite
        fields = ['id', 'task', 'user_name',  'favorite']


class MyFavoriteDetailSerializer(serializers.ModelSerializer):
    favorite = TaskListSerializer(read_only=True)
    user_name = UserProfileSerializer(read_only=True)
    task = TaskListSerializer(read_only=True)

    class Meta:
        model = MyFavorite
        fields = ['id', 'task', 'user_name', 'favorite', 'all_favorite']

