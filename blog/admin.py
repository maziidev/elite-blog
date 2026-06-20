from django.contrib import admin

from .models import Category, Page, Post, Tag

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display=['name', 'slug']
    prepopulated_fields={'slug': ('name',)}

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_published', 'published_date']
    list_filter = ['is_published', 'category']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal=['tags']


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display=['title', 'slug']
    search_fields = ['title', 'content']
    prepopulated_fields={'slug':('title',)}