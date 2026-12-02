from django.db import models


class Todo(models.Model):
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = "todos"  # explicitly tells Django: "This Todo model belongs to the 'todos' app."

    def __str__(self):
        return self.title

    @classmethod
    def delete_by_id(cls, pk):
        # 1. Look for the item
        todo = cls.objects.filter(pk=pk).first()

        # 2. If it doesn't exist, return False to tell the view
        if not todo:
            return False

        # 3. Custom business logic (e.g., logging) can go here
        # print(f"Deleting task: {todo.title}")

        # 4. Trigger the actual database deletion
        todo.delete()

        # 5. Return True to tell the view it was successful
        return True

    @staticmethod
    def calculate_quotient(p1, p2):
      if p2 == 0:
        return None
      return p1 / p2