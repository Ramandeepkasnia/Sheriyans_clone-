from django.contrib import admin
from .models import Course

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'language',
        'discounted_price',
        'original_price',
        'is_live',
    )
    prepopulated_fields = {'slug': ('title',)}
