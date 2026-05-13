from django.shortcuts import render
from .models import Book

# Create your views here.
def home(request):
    return render(request, 'home.html')

def books(request):
    all_books = Book.objects.all()
    return render(request, 'books.html', {'books': all_books})