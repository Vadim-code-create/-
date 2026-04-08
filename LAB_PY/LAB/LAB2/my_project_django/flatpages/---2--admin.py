# Register your models here.
from django.contrib import admin
from .models import FlatPage

@admin.register(FlatPage)
class FlatPageAdmin(admin.ModelAdmin):
    list_display = ('title', 'url')
    search_fields = ('title', 'content')


