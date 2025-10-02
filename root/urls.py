from django.contrib import admin
from django.urls import path
from app.views import ChatAPIView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('chat/', ChatAPIView.as_view(), name='chat-api'),
]
