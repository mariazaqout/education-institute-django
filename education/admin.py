from django.contrib import admin
from .models import Student, Course, Task
from .models import Blacklist

# Register your models here.
admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Task)


class BlacklistAdmin(admin.ModelAdmin):
    list_display = ("student", "teacher_rating", "created_at")


admin.site.register(Blacklist, BlacklistAdmin)
