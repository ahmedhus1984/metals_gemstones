from django.urls import path
from . import views

app_name = "todos"

urlpatterns = [
  path("hello/", views.hello_world_view, name="hello"),
  path("python/", views.hello_python_view, name="python_hello"),
  path("", views.todo_list, name="list"),
  path("<int:pk>/toggle/", views.toggle_todo, name="toggle_todo"),
  path("<int:pk>/delete/", views.delete_todo, name="delete_todo"),
  path("htmlRender/", views.render_html_view, name="hello_render_html"),
  path("htmlRenderPathVar/<str:p1>/", views.render_html_path_var, name="render_html_path_var"),
  path("htmlRenderNum/<int:p1>&<int:p2>/", views.render_division, name="division"),
  path("getQuery/", views.render_get_query, name="render_query"),
  path("redirect_test/", views.hi_world, name="hi"),
  path("postExample/", views.post_example, name="post_eg"), #should not be able to 'get'
  path("postSuccess/", views.post_example, name="post_success"),
  path("submitPost/", views.submit_example, name="submit_eg"),
  path("submitDjangoForm/", views.submit_django_form, name="submit_django"),
]