
from django.shortcuts import render, redirect
from .models import Post
from .form import ContactFormForm

def index(request):
    posts = Post.objects.all().order_by('-date')
    return render(request, 'blog/index.html', {'posts': posts})

def contact(request):
    if request.method == 'POST':
        form = ContactFormForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'blog/contact.html', {'form': ContactFormForm(), 'success': True})
    else:
        form = ContactFormForm()
    return render(request, 'blog/contact.html', {'form': form})