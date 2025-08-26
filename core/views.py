from django.shortcuts import render, get_object_or_404, redirect  
from django.views.decorators.http import require_POST  
from django.utils import timezone
from .models import Task
from django.urls import reverse
from .forms import TaskForm


# Helper: date du jour en FR (JJ/MM/AAAA)
def today_fr():
    return timezone.localdate().strftime('%d/%m/%Y')


# Accueil (statique + date)
def home_view(request):
    context = {
        'today': today_fr(),
    }
    return render(request, 'core/home.html', context)


# À propos (statique + date)
def about_view(request):
    context = {
        'today': today_fr(),
    }
    return render(request, 'core/about.html', context)


# Liste complète (ORM: all + order_by, + count)
def task_list_view(request):
    tasks_qs = Task.objects.all().order_by('-created_at')
    total = tasks_qs.count()
    done = tasks_qs.filter(completed=True).count()
    todo = tasks_qs.filter(completed=False).count()


    context = {
    'today': today_fr(),
    'tasks': tasks_qs,
    'total': total,
    'done': done,
    'todo': todo,
}
    return render(request, 'core/task_list.html', context)


# Liste filtrée (exigence: filter(...))
def task_active_view(request):
    active_qs = Task.objects.filter(completed=False).order_by('-created_at')
    context = {
        'today': today_fr(),
        'tasks': active_qs,
        'subtitle': 'Tâches actives (completed = False)',
        'total': active_qs.count(),
}
    return render(request, 'core/task_list_filtered.html', context)


# Détail par id
def task_detail_view(request, id: int):
    task = get_object_or_404(Task, id=id)
    context = {
        'today': today_fr(),
        'task': task,
}
    return render(request, 'core/task_detail.html', context)

@require_POST
def task_toggle_view(request, id: int):
    from .models import Task
    task = get_object_or_404(Task, id=id)
    task.completed = not task.completed
    task.save(update_fields=['completed'])
    # Retourne là d’où on vient (hidden input 'next' sinon Referer, sinon /liste/)
    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/liste/'
    return redirect(next_url)

def task_create_view(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)  # completed=False par défaut, created_at auto
            task.save()
            next_url = request.POST.get("next") or reverse("list")
            return redirect(next_url)
    else:
        form = TaskForm()

    # today_fr() existe déjà dans tes vues
    return render(request, "core/task_form.html", {"form": form, "today": today_fr()})