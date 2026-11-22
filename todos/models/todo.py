from django.db import models


class Todo(models.Model):
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = "todos" # explicitly tells Django: "This Todo model belongs to the 'todos' app."

    def __str__(self):
        return self.title