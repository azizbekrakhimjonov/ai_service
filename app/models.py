from django.db import models

class Chat_history(models.Model):
    user_id = models.CharField(max_length=25)
    prompt = models.TextField()
    response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"User: {self.user_id[:20]}... | Bot: {self.prompt[:20]}..."
