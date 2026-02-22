from django.contrib import admin
from .models import Student, Category, Achievement, Department, Course, Batch


class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'email',
        'register_number',
        'batch',
        'get_course',
        'get_department',
        'status'
    )

    def get_course(self, obj):
        return obj.batch.course.name

    def get_department(self, obj):
        return obj.batch.course.department.name

    get_course.short_description = 'Course'
    get_department.short_description = 'Department'


admin.site.register(Student, StudentAdmin)

admin.site.register(Category)
admin.site.register(Achievement)
admin.site.register(Department)
admin.site.register(Course)
admin.site.register(Batch)
