from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.http import HttpRequest
from .forms import TaskForm
from .models import TaskModel


def home(request):
    tasks = TaskModel.objects.all().order_by('-id')

    paginator = Paginator(tasks, 8)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    for task in page_obj:
        if task.description:
            task.description = task.description.strip()

    context = {
        "page_obj": page_obj
    }
    return render(request, 'home.html', context)


def add(request):
    if request.method == "POST":
        form_ = TaskForm(request.POST)
        if form_.is_valid():
            form_.save()
            return redirect("home")

    else:
        form_ = TaskForm()

    context = {
        "form": form_
    }
    return render(request, 'add.html', context)


def remove(request: HttpRequest, id):
    task = get_object_or_404(TaskModel, id=id)
    task.delete()
    return redirect("home")


def edit(request: HttpRequest, id):
    task = get_object_or_404(TaskModel, id=id)
    if request.method == "POST":
        form_ = TaskForm(request.POST, instance=task)
        if form_.is_valid():
            form_.save()
            return redirect("home")
    form_ = TaskForm(instance=task)
    context = {
        'form': form_
    }
    return render(request, 'edit.html', context)


def description(request, id):
    task = get_object_or_404(TaskModel, id=id)
    return render(request, 'description.html', {"task": task})


def completed(request):
    completed_tasks = TaskModel.objects.filter(completed=True).order_by('-id')
    paginator = Paginator(completed_tasks, 8)

    page_number = request.GET.get('page')
    page_completed_tasks = paginator.get_page(page_number)

    context = {
        "page_completed_tasks": page_completed_tasks
    }
    return render(request, 'completed.html', context)


def pending(request):
    pending_tasks = TaskModel.objects.filter(completed=False).order_by('-id')
    paginator = Paginator(pending_tasks, 8)

    page_number = request.GET.get('page')
    page_pending_tasks = paginator.get_page(page_number)

    context = {
        "page_pending_tasks": page_pending_tasks
    }
    return render(request, 'pending.html', context)
