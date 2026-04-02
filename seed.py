"""
Seed script – populates the database with sample tasks.
Run:  python manage.py shell < seed.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')
django.setup()

from tasks.models import Task

sample_tasks = [
    {
        'title': 'Set up Railway project',
        'description': 'Create a new project on Railway and link it to the GitHub repository.',
        'status': 'completed',
        'priority': 'high',
    },
    {
        'title': 'Configure environment variables',
        'description': 'Add SECRET_KEY, DATABASE_URL, and ALLOWED_HOSTS to Railway environment settings.',
        'status': 'completed',
        'priority': 'high',
    },
    {
        'title': 'Provision PostgreSQL database',
        'description': 'Add a PostgreSQL plugin on Railway and note the DATABASE_URL.',
        'status': 'completed',
        'priority': 'high',
    },
    {
        'title': 'Implement CRUD operations',
        'description': 'Build Create, Read, Update, and Delete endpoints for the Task model.',
        'status': 'in_progress',
        'priority': 'medium',
    },
    {
        'title': 'Design responsive UI',
        'description': 'Create a modern dark-themed dashboard with stats, filters, and task cards.',
        'status': 'in_progress',
        'priority': 'medium',
    },
    {
        'title': 'Write documentation report',
        'description': 'Document the deployment process, challenges, and Railway vs Heroku comparison.',
        'status': 'pending',
        'priority': 'medium',
    },
    {
        'title': 'Add CI/CD pipeline',
        'description': 'Set up GitHub Actions for linting and ensure Railway auto-deploys on push.',
        'status': 'pending',
        'priority': 'low',
    },
    {
        'title': 'Test scalability options',
        'description': 'Research Railway usage-based pricing and document a scaling plan.',
        'status': 'pending',
        'priority': 'low',
    },
]

created = 0
for data in sample_tasks:
    task, was_created = Task.objects.get_or_create(
        title=data['title'],
        defaults=data,
    )
    if was_created:
        created += 1

print(f'Seeded {created} tasks (skipped {len(sample_tasks) - created} duplicates).')
