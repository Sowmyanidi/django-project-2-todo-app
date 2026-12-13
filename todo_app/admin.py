from django.contrib import admin
from . models import Task

class TaskAdmin(admin.ModelAdmin):  #to change the display in the admin dashboard
    list_display = ("task", "is_completed", "updated_at")  #list of fields you want to see in the table
    search_fields = ("task",)  #you can add a search field

# Register your models here.
admin.site.register(Task, TaskAdmin)