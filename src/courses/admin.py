from cloudinary import CloudinaryImage
from django.contrib import admin
from .models import Course, Lesson
from django.utils.html import format_html
# Register your models here.

class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 0
    #fields = ['title', 'status', 'can_preview']
    readonly_fields = ['updated']    


class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInline]
    list_display = ['title', 'access', 'status']
    list_filter = ['access', 'status']
    fields = ['title', 'description', 'access', 'status', 'image', 'display_image']
    readonly_fields = ['display_image']
#
    def display_image(self, obj, *args, **kwargs):
        if obj.image:
            url = obj.image_admin_url
            return format_html(f'<img src="{url}" >', url)
        return "No Image"
        
    display_image.short_description = 'Course Image'



admin.site.register(Course, CourseAdmin)