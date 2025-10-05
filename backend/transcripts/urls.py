
from django.urls import path
from . import views
urlpatterns = [
    path('', views.TranscriptList.as_view()),
]
