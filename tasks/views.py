import logging
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import Task
from .forms import TaskForm

logger = logging.getLogger(__name__)


def task_list(request):
    """Display all tasks – the main dashboard."""
    tasks = Task.objects.all()

    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter:
        tasks = tasks.filter(status=status_filter)
        logger.info(f"Filtered tasks by status: {status_filter}")

    # Filter by priority if provided
    priority_filter = request.GET.get('priority')
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)
        logger.info(f"Filtered tasks by priority: {priority_filter}")

    # Stats for dashboard
    stats = {
        'total': Task.objects.count(),
        'pending': Task.objects.filter(status='pending').count(),
        'in_progress': Task.objects.filter(status='in_progress').count(),
        'completed': Task.objects.filter(status='completed').count(),
    }

    logger.info(f"Task list loaded – {stats['total']} total tasks")

    context = {
        'tasks': tasks,
        'stats': stats,
        'current_status': status_filter,
        'current_priority': priority_filter,
    }
    return render(request, 'tasks/task_list.html', context)


def task_create(request):
    """Create a new task."""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            logger.info(f"Task created: '{task.title}' (ID: {task.id})")
            messages.success(request, f'Task "{task.title}" created successfully!')
            return redirect('task_list')
        else:
            logger.warning(f"Task creation failed – form errors: {form.errors}")
            messages.error(request, 'Please correct the errors below.')
    else:
        form = TaskForm()

    return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Create'})


def task_update(request, pk):
    """Update an existing task."""
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            task = form.save()
            logger.info(f"Task updated: '{task.title}' (ID: {task.id})")
            messages.success(request, f'Task "{task.title}" updated successfully!')
            return redirect('task_list')
        else:
            logger.warning(f"Task update failed – form errors: {form.errors}")
            messages.error(request, 'Please correct the errors below.')
    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Update', 'task': task})


def task_delete(request, pk):
    """Delete a task."""
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        title = task.title
        task_id = task.id
        task.delete()
        logger.info(f"Task deleted: '{title}' (ID: {task_id})")
        messages.success(request, f'Task "{title}" deleted successfully!')
        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


def health_check(request):
    """Health check endpoint for Railway monitoring."""
    try:
        # Test database connection
        Task.objects.count()
        db_status = 'connected'
    except Exception as e:
        logger.error(f"Health check – database error: {e}")
        db_status = 'error'

    return JsonResponse({
        'status': 'healthy' if db_status == 'connected' else 'unhealthy',
        'database': db_status,
    })
