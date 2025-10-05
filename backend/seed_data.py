
"""Seed script to create sample users, courses, lessons using Django ORM (works with Djongo)."""
import os, django, sys
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'microcourses.settings')
django.setup()
from django.contrib.auth import get_user_model
from courses.models import Course, Lesson
User = get_user_model()
def run():
    if not User.objects.filter(username='learner1').exists():
        learner = User.objects.create_user('learner1', email='learner1@example.com', password='password')
        creator = User.objects.create_user('creator1', email='creator1@example.com', password='password', is_creator=True)
        admin = User.objects.create_superuser('admin','admin@example.com','adminpass')
        c = Course.objects.create(creator=creator, title='Intro to Python', description='Learn Python basics', published=True)
        Lesson.objects.create(course=c, title='Variables', position=1, content='Variables lesson')
        Lesson.objects.create(course=c, title='Control Flow', position=2, content='If, loops')
        print('Seeded sample users and course.')
    else:
        print('Seed already present.')
if __name__ == '__main__':
    run()
