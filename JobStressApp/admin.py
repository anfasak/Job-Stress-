from django.contrib import admin

from .models import *

# Register your models here.
admin.site.register(LoginTable)
admin.site.register(EmployeeTable)
admin.site.register(ComplaintTable)
admin.site.register(FeedbackTable)
admin.site.register(ManagerTable)
admin.site.register(TaskTable)
admin.site.register(AssignTable)
admin.site.register(ReportTable)
admin.site.register(AttendanceTable)