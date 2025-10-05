from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post, Category

# Posts
class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'

class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'

class PostCreateView(CreateView):
    model = Post
    fields = ['title', 'content', 'categories', 'author']
    template_name = 'blog/post_form.html'

class PostUpdateView(UpdateView):
    model = Post
    fields = ['title', 'content', 'categories']
    template_name = 'blog/post_form.html'

class PostDeleteView(DeleteView):
    model = Post
    success_url = reverse_lazy('post_list')
    template_name = 'blog/post_confirm_delete.html'

# Categories
class CategoryListView(ListView):
    model = Category
    template_name = 'blog/category_list.html'

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'blog/category_detail.html'

class CategoryCreateView(CreateView):
    model = Category
    fields = ['name']
    template_name = 'blog/category_form.html'

class CategoryUpdateView(UpdateView):
    model = Category
    fields = ['name']
    template_name = 'blog/category_form.html'

class CategoryDeleteView(DeleteView):
    model = Category
    success_url = reverse_lazy('category_list')
    template_name = 'blog/category_confirm_delete.html'
