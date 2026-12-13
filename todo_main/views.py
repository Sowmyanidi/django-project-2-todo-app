from django.http import HttpResponse
from django.shortcuts import render
from todo_app.models import Task

def home(request):
    incomplete_tasks = Task.objects.filter(is_completed = False)
    completed_tasks = Task.objects.filter(is_completed = True)
    context = {
        "incomplete_tasks" : incomplete_tasks,
        "completed_tasks" : completed_tasks
    }
    return render(request, 'home.html', context)