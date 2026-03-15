from django.contrib import admin
from .models import Words

class WordsModel(admin.ModelAdmin):
    list_display = ["quote_txt","author","pub_date"]
    search_fields = ["quote_txt","author"]
    list_filter = ["pub_date"]
    
admin.site.register(Words, WordsModel)



















