from django.shortcuts import render, get_object_or_404,redirect
from .models import Blog
from django.contrib.admin.views.decorators import staff_member_required
from .forms import BlogForm

def blog_list(request):
    blogs = Blog.objects.order_by('-created_at')
    return render(request, 'blog/blogs.html', {'blogs': blogs})

def blog_detail(request, slug):
    blog = get_object_or_404(Blog, slug=slug)
    return render(request, 'blog/blog_details.html', {'blog': blog})


@staff_member_required
def add_blog(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.save()
            return redirect('blog_list')
    else:
        form = BlogForm()
    return render(request, 'blog/add_blog.html', {'form': form})
