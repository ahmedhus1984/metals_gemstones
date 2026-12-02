from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.http import HttpResponse
from todos.models import Todo


# Create your views here.
def hello_world_view(request):
  return HttpResponse('hello, world!')

def hello_python_view(request):
  return HttpResponse('hello, python world!')

def todo_list(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        if title:
            Todo.objects.create(title=title)
        return redirect("todos:list")

    todos = Todo.objects.order_by("-created_at")
    return render(request, "todos/todo_list.html", {"todos": todos})

def toggle_todo(request, pk):
    if request.method == "POST":
        todo = get_object_or_404(Todo, pk=pk)
        todo.completed = not todo.completed
        todo.save(update_fields=["completed"])
    return redirect("todos:list")

def delete_todo(request, pk):
    if request.method == "POST":
        success = Todo.delete_by_id(pk)
        
        if success:
            messages.success(request, "Task deleted successfully.")
        else:
            messages.error(request, "That task does not exist or was already deleted.")
            
    return redirect("todos:list")