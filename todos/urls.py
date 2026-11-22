from django.urls import path
from . import views

app_name = "todos"

urlpatterns = [
  path("hello/", views.hello_world_view, name="hello"),
  path("", views.todo_list, name="list"),
]