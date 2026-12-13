from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# Create your views here.
def addTask(request):
    task = request.POST.get("task", "").strip()
    if len(task) > 0:
        Task.objects.create(task=task)
    else:
        context = {
            "incomplete_tasks": Task.objects.filter(is_completed=False),
            "completed_tasks": Task.objects.filter(is_completed=True),
            "task_error": "Task cannot be empty",
        }
        return render(request, "home.html", context)
    return redirect("home")

def markAsDone(request, pk):
    task = get_object_or_404(Task, pk = pk)
    task.is_completed = True
    task.save()
    return redirect("home")

def markAsUnDone(request, pk):
    task = get_object_or_404(Task, pk = pk)
    task.is_completed = False
    task.save()
    return redirect("home")

def editTask(request, pk):
    getTask = get_object_or_404(Task, pk = pk)
    if(request.method == "POST"):
        newTask = request.POST["task"]
        getTask.task = newTask
        getTask.save()
        
        return redirect("home")
    else:
        context = {
            "getTask" : getTask,
        }
        return render(request, 'editTask.html', context)
    
def deleteTask(request, pk):
    task = get_object_or_404(Task, pk = pk)
    task.delete()
    return redirect("home")
