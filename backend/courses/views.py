
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Course, Lesson, Enrollment, Progress, Certificate
from .serializers import CourseSerializer, LessonSerializer, EnrollmentSerializer, ProgressSerializer, CertificateSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        qs = Course.objects.all()
        user = self.request.user
        if user.is_authenticated and user.is_staff:
            return qs
        return qs.filter(published=True)

    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)

class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        data['learner'] = request.user.id
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mark_progress(request):
    enrollment_id = request.data.get('enrollment')
    lesson_id = request.data.get('lesson')
    completed = bool(request.data.get('completed', True))
    try:
        enrollment = Enrollment.objects.get(id=enrollment_id, learner=request.user)
    except Enrollment.DoesNotExist:
        return Response({'detail':'Enrollment not found'}, status=404)
    progress, _ = Progress.objects.get_or_create(enrollment=enrollment, lesson_id=lesson_id)
    progress.completed = completed
    progress.save()
    total_lessons = enrollment.course.lessons.count()
    completed_count = enrollment.progress_items.filter(completed=True).count()
    if total_lessons>0 and completed_count>=total_lessons:
        cert = Certificate.issue_for_enrollment(enrollment)
        serializer = CertificateSerializer(cert)
        return Response({'progress': ProgressSerializer(progress).data, 'certificate': serializer.data})
    return Response({'progress': ProgressSerializer(progress).data})
