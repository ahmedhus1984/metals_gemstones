from django.shortcuts import redirect, render
from django.http import HttpResponse
from todos.models import Todo

# Create your views here.
def hello_world_view(request):
  return HttpResponse('hello, world!')


def todo_list(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        if title:
            Todo.objects.create(title=title)
        return redirect("todos:list")

    todos = Todo.objects.order_by("-created_at")
    return render(request, "todo_list.html", {"todos": todos})