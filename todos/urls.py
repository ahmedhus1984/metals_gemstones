from django.urls import path
from . import views

app_name = "todos"

urlpatterns = [
  path("hello/", views.hello_world_view, name="hello"),
  path("python/", views.hello_python_view, name="python_hello"),
  path("", views.todo_list, name="list"),
  path("<int:pk>/toggle/", views.toggle_todo, name="toggle_todo"),
  path("<int:pk>/delete/", views.delete_todo, name="delete_todo"),
]