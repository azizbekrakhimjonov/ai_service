from django.contrib import admin
from .models import Chat_history

@admin.register(Chat_history)
class ChatHistoryAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'prompt', 'response', 'created_at')
    search_fields = ('user_id', 'prompt', 'response')
    list_filter = ('created_at',)