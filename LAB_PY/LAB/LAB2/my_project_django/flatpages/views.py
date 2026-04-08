# Create your views here.
from django.shortcuts import render
from .models import FlatPage

def home(request):
    try:
        page = FlatPage.objects.get(url='/')
        content = page.content
    except FlatPage.DoesNotExist:
        content = "Hello World! Это тестовая страница."
    
    return render(request, 'flatpages/home.html', {'content': content})

