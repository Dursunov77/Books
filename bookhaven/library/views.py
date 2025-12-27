from django.shortcuts import render, get_object_or_404
from .models import Book

def index(request):
    books = Book.objects.select_related('author').prefetch_related('genres').order_by('-created_at')
    return render(request, 'index.html', {'books': books})

def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return render(request, 'book_detail.html', {'book': book})