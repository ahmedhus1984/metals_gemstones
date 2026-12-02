from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.http import HttpResponse
from todos.models import Todo


# Create your views here.
def hello_world_view(render):
  return HttpResponse('hello, world!')

def hello_python_view(render):
  return HttpResponse('hello, python world!')

#test html render
def render_html_view(request):
  return render(request, 'todos/hello.html')

#test html parameter based on path variable input
def render_html_path_var(request, p1):
  return render(request, 'todos/hello_param.html', {"name": p1})

#test html parameter operations via models based on path variable input
def render_division(request, p1, p2):
  myQuotient=Todo.calculate_quotient(p1, p2)
  return render(request, 'todos/division.html', {"dividend": p1, "divisor": p2, "quotient": myQuotient})

#test query
def render_get_query(request):
  query=request.GET.get("yourUncle")
  return render(request, 'todos/your_query.html', {"yourUncle": query})

#test redirect
def hi_world(request):
  return redirect('todos:hello') #redirect using the nickname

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