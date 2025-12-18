from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(models.Model):
    user_name = models.CharField(max_length=32)
    surname = models.CharField(max_length=32)
    age = models.PositiveSmallIntegerField()
    user_image = models.ImageField()
    phone_number = PhoneNumberField(default='+996')
    date_register = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_name


class Task(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    completed = models.BooleanField(default=False)
    history_theme = models.CharField(max_length=50)
    my_favorite_theme = models.CharField(max_length=50)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user} - {self.title}'


class MyHistory(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='history')
    history_theme = models.CharField(max_length=30)
    all_history = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.history_theme


class MyFavorite(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='favorite')
    favorite_theme = models.CharField(max_length=30)
    all_favorite = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.favorite_theme
