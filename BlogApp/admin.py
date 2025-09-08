from django.contrib import admin
from .models import Post

# Register your models here.


class PostAdmin(admin.ModelAdmin):
    list_display=('title','content','get_author_username','updated_at','created_at')
    list_filter=('author',)
    search_fields=('title','content')

    def get_author_username(self, obj):
        return obj.author.username
    get_author_username.short_description='Author Username'

admin.site.register(Post, PostAdmin)