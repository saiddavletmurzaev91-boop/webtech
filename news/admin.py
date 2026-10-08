from django.contrib import admin
from .models import News, Profile


class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'updated_at', 'is_published')


class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'birth_date', 'phone')
    list_filter = ('birth_date',)
    list_editable = ('phone',)
    search_fields = ('user__username', 'phone')


admin.site.register(News, NewsAdmin)
admin.site.register(Profile, ProfileAdmin)