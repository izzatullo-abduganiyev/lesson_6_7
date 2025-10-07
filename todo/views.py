from django.shortcuts import get_object_or_404, redirect, render

from todo.models import ToDo

# Create your views here.
def base(request):
    tasks = ToDo.objects.all()
    return render(request, 'todo/base.html', {'tasks': tasks})


def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        comment = request.POST.get('comment')
        if title:
            ToDo.objects.create(title=title, comment=comment)
        return redirect('base')
    return render(request, 'todo/add_task.html')


def edit_task(request, task_id):
    task = ToDo.objects.get(id=task_id)
    if request.method == 'POST':
        title = request.POST.get('title')
        comment = request.POST.get('comment')
        if title:
            task.title = title
            task.comment = comment
            task.save()
        return redirect('base')
    return render(request, 'todo/edit_task.html', {'task': task})


def delete_task(request, task_id):
    task = get_object_or_404(ToDo, id=task_id)
    if request.method == "POST":
        task.delete()
        return redirect('base')
    return render(request, 'todo/delete_task.html', {'task': task})

