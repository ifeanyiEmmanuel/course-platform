from django.db import models
import helpers
from cloudinary.models import CloudinaryField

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


# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True, null=True)
    #image = models.ImageField(upload_to=handle_upload, blank=True, null=True)
    image = CloudinaryField('image', blank=True, null=True)
    access = models.CharField(max_length=20, choices=AccessRequirement.choices, default=AccessRequirement.EMAIL_REQUIRED)
    status = models.CharField(max_length=20, choices=PublisheStatus.choices, default=PublisheStatus.DRAFT)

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
    

