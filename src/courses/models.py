from django.db import models


class AccessRequirement(models.TextChoices):
    ANYONE = 'any', 'Anyone'
    EMAIL_REQUIRED = 'email_required', 'Email required'

class PublisheStatus(models.TextChoices):
    PUBLISHED = 'pub', 'Published'
    DRAFT = 'draft', 'Draft'
    COMING_SOON = 'soon', 'Coming Soon'

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True, null=True)
    #image = models.ImageField(upload_to='course_images/')
    access = models.CharField(max_length=10, choices=AccessRequirement.choices, default=AccessRequirement.ANYONE)
    status = models.CharField(max_length=10, choices=PublisheStatus.choices, default=PublisheStatus.DRAFT)

    @property
    def is_published(self):
        return self.status == PublisheStatus.PUBLISHED

