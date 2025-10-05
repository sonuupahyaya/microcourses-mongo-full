
from django.db import models
from django.conf import settings
import hashlib
class Course(models.Model):
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_courses')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True)
    position = models.PositiveIntegerField()
    transcript = models.TextField(blank=True)
    class Meta:
        unique_together = ('course','position')
        ordering = ['position']
    def save(self,*args,**kwargs):
        if not self.transcript:
            self.transcript = f"Auto-transcript for lesson '{self.title}'"
        super().save(*args,**kwargs)
class Enrollment(models.Model):
    learner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)
class Progress(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name='progress_items')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
class Certificate(models.Model):
    enrollment = models.OneToOneField(Enrollment, on_delete=models.CASCADE, related_name='certificate')
    issued_at = models.DateTimeField(auto_now_add=True)
    serial = models.CharField(max_length=128, unique=True)
    @classmethod
    def issue_for_enrollment(cls,enrollment):
        base = f"{enrollment.id}:{enrollment.learner_id}:{enrollment.course_id}:{enrollment.enrolled_at.isoformat()}"
        serial = hashlib.sha256(base.encode()).hexdigest()
        cert, _ = cls.objects.get_or_create(enrollment=enrollment, defaults={'serial':serial})
        return cert
