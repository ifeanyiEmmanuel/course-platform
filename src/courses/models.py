import uuid
from django.db import models
import helpers
from cloudinary.models import CloudinaryField
from django.utils.text import slugify

helpers.cloudinary_init()
class AccessRequirement(models.TextChoices):
    ANYONE = 'any', 'Anyone'
    EMAIL_REQUIRED = 'email_required', 'Email required'

class PublisheStatus(models.TextChoices):
    PUBLISHED = 'pub', 'Published'
    DRAFT = 'draft', 'Draft'
    COMING_SOON = 'soon', 'Coming Soon'

def handle_upload(instance, filename):
    return f'{filename}'

def get_public_id_prefix(instance, *args, **kwargs):
    title = instance.title
    if title:
        slug = slugify(title)
        unique_id = str(uuid.uuid4()).replace('-', '')[:5]
        return f'courses/{slug}-{unique_id}'
    if instance.id:
        return f'courses/{instance.id}'

    return 'courses'

def get_display_name(instance, *args, **kwargs):
    title = instance.title
    if title:
       return title
    return 'Course Upload'

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True, null=True)
    #image = models.ImageField(upload_to=handle_upload, blank=True, null=True)
    image = CloudinaryField('image',
    blank=True,
    null=True,
    public_id_prefix=get_public_id_prefix,
    display_name=get_display_name,
    tags = ['course', 'thumbnail'])
    access = models.CharField(max_length=20, choices=AccessRequirement.choices, default=AccessRequirement.EMAIL_REQUIRED)
    status = models.CharField(max_length=20, choices=PublisheStatus.choices, default=PublisheStatus.DRAFT)


    def __str__(self):
        return self.title




    @property
    def is_published(self):
        return self.status == PublisheStatus.PUBLISHED
    

    @property
    def image_admin_url(self):
        if not self.image:
            return ""
        image_options = {
            'width': 200,
            }
        url = self.image.build_url(**image_options)
        return url
    

    def get_image_thumbnail(self, as_html=False,width=500):
        if not self.image:
            return ""
        image_options = {
            'width': width,
            }
        if as_html:
            #CloudinaryImage(str(self.image)).image(**image_options)
            return self.image.image(**image_options)
        #CloudinaryImage(str(self.image)).build_url(**image_options)
        url = self.image.build_url(**image_options)
        return url
    

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='course')
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True, null=True)
    thumbnail = CloudinaryField('image', blank=True, null=True)
    video =CloudinaryField('video', blank=True, null=True, resource_type='video')
    order = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=PublisheStatus.choices, default=PublisheStatus.DRAFT)
    can_preview = models.BooleanField(default=False, help_text="if user can does not have access to the course, can they preview this lesson?")
    updated = models.DateTimeField(auto_now=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order','-updated']    