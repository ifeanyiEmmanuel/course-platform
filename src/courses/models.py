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

def generate_public_id(instance, *args, **kwargs):
    title = instance.title
    unique_id = str(uuid.uuid4()).replace('-', '')
    if not title:
        return unique_id
     
    slug = slugify(title)
    unique_id_short =unique_id[:5]
    return f'courses/{slug}-{unique_id_short}'


def get_public_id_prefix(instance, *args, **kwargs):
    if hasattr(instance, "path"):
        path = instance.path
        if path.startswith('/'):
             path = path[1:]
        if path.endswith('/'):
            path = path[:-1]
    
        return path
    public_id = instance.public_id
    model_class = instance.__class__
    model_name = model_class.__name__
    model_name_slug = slugify(model_name)
    if not public_id:
        return f"{model_name_slug}"
    return f"{model_name_slug}/{public_id}"
    

def get_display_name(instance, *args, **kwargs):
    if hasattr(instance, 'get_display_name'):
        return instance.get_display_name()
    elif hasattr(instance, 'title'):
        return instance.title
    model_class = instance.__class__
    model_name = instance.model_class.__name__
    return f"{model_name} Upload"

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True, null=True)
    public_id = models.CharField(max_length=130, blank=True, null=True)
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
    
    def save(self, *args, **kwargs):
        if self.public_id == "" or self.public_id is None:
            self.public_id =generate_public_id(self)
            super().save(*args, **kwargs)

    def get_absolute_url(self):
        return self.path
    
    @property
    def path(self):
        return f"{self.public_id}"



    def get_display_name(self):
        return f"{self.title} - Course"





    @property
    def is_published(self):
        return self.status == PublisheStatus.PUBLISHED
    

    @property
    def image_admin_url(self):
        result = helpers.get_cloudinary_image_object(self, field_name="image", as_html=False, width=200)
        return result 
    

    def get_image_thumbnail(self, as_html=False,width=500):
        result =helpers.get_cloudinary_image_object(self, field_name="image", as_html=as_html, width=width)
        return result
    
    def get_image_detail(self, as_html=False,width=750):
        result =helpers.get_cloudinary_image_object(self, field_name="image", as_html=as_html, width=width)
        return result
    

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='course')
    title = models.CharField(max_length=120)
    public_id = models.CharField(max_length=130, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    thumbnail = CloudinaryField('image',
                public_id_prefix=get_public_id_prefix,
                display_name=get_display_name,
                tags = ['thumbnail','lesson'], 
                blank=True, null=True)
    video =CloudinaryField('video',
            public_id_prefix=get_public_id_prefix,
            display_name=get_display_name,
            tags = ['video','lesson'],
            blank=True, null=True, resource_type='video')
    order = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=PublisheStatus.choices, default=PublisheStatus.DRAFT)
    can_preview = models.BooleanField(default=False, help_text="if user can does not have access to the course, can they preview this lesson?")
    updated = models.DateTimeField(auto_now=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order','-updated']


    def save(self, *args, **kwargs):
        if self.public_id == "" or self.public_id is None:
            self.public_id =generate_public_id(self)
            super().save(*args, **kwargs)    
    
    @property
    def path(self):
        course_path = self.course.path
        if course_path.endswith('/'):
            course_path = course_path[:-1]
        return f"{course_path}/lessons/{self.public_id}"

    def get_display_name(self):
        return f"{self.title} - {self.course.get_display_name()}"
    

   