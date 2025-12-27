from django.contrib import admin
from .models import Book, Author, Genre

admin.site.register(Author)
admin.site.register(Genre)

class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'created_at')
    list_filter = ('genres', 'author')


admin.site.register(Book, BookAdmin)