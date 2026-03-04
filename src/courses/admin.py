import helpers
from cloudinary import CloudinaryImage
from django.contrib import admin
from .models import Course, Lesson
from django.utils.html import format_html
# Register your models here.

class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 0
    fields = ['title', 'description', 'thumbnail','display_thumbnail', 'video', 'order', 'status', 'public_id', 'updated']
    readonly_fields = ['public_id', 'updated', 'display_thumbnail']

    def display_thumbnail(self, obj, *args, **kwargs):
        if obj.thumbnail:
            url = helpers.get_cloudinary_image_object(obj, field_name="thumbnail", as_html=False, width=200)
            print("Thumbnail URL:", url)  # Debugging statement
            return format_html(f'<img src="{url}" >', url)
        return "No Thumbnail"
    
    display_thumbnail.short_description = 'Thumbnail'


class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInline]
    list_display = ['title', 'access', 'status']
    list_filter = ['access', 'status']
    fields = ['public_id', 'title', 'description', 'access', 'status', 'image', 'display_image']
    readonly_fields = ['public_id', 'display_image']
#
    def display_image(self, obj, *args, **kwargs):
        if obj.image:
            url = obj.image_admin_url
            return format_html(f'<img src="{url}" >', url)
        return "No Image"
        
    display_image.short_description = 'Course Image'



admin.site.register(Course, CourseAdmin)