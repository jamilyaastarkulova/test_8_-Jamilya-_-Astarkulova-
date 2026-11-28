from django.contrib import admin
from webapp.models import Product, Review

admin.site.register(Review)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'content')
    # list_filter = ('author',)
    search_fields = ('title', 'content')
    fields = ('id', 'title', 'content', 'category', 'picture')
    readonly_fields = ('id', 'category', 'picture')
