
from django.urls import path, include
from rest_framework import routers
from .views import CourseViewSet, LessonViewSet, EnrollmentViewSet, mark_progress
router = routers.DefaultRouter()
router.register('', CourseViewSet, basename='course')
router.register('lessons', LessonViewSet, basename='lesson')
router.register('enrollments', EnrollmentViewSet, basename='enrollment')
urlpatterns = [
    path('', include(router.urls)),
    path('progress/mark/', mark_progress),
]
