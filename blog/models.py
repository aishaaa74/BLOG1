from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

# Категории
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)  # название категории

    def __str__(self):
        return self.name  # чтобы в админке показывалось имя

    def get_absolute_url(self):
        return reverse('category_detail', args=[str(self.id)])

# Посты
class Post(models.Model):
    title = models.CharField(max_length=200)  # заголовок
    content = models.TextField()  # текст
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # связь с пользователем
    categories = models.ManyToManyField(Category, related_name='posts')  # связь с категориями
    created_at = models.DateTimeField(auto_now_add=True)  # дата создания

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('post_detail', args=[str(self.id)])


# Create your models here.
