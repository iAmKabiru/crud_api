import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from api.models import Task

def seed_data(count=50):
    print(f"Seeding {count} tasks...")
    tasks = []
    for i in range(1, count + 1):
        tasks.append(Task(
            title=f"Sample Task {i}",
            description=f"This is the description for sample task number {i}.",
            completed=i % 2 == 0
        ))
    
    Task.objects.bulk_create(tasks)
    print(f"Successfully created {count} tasks.")

if __name__ == "__main__":
    seed_data(50)
