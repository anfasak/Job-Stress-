from django.forms.models import ModelForm

from .models import *

class ComplaintForms(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['Reply']

class SendComplaintForm(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['EmployeeID','Complaint','Description']
        
class TaskForm(ModelForm):
    class Meta:
        model=TaskTable
        fields=['Description','Task','Priority']
        
class EmployeeForm(ModelForm):
    class Meta:
        model=EmployeeTable
        fields=['LOGINID','Name','Gender','PhoneNumber','Email']       
        
class FeedbackForm(ModelForm):
    class Meta:
        model=FeedbackTable
        fields=['EmployeeID','feedback','Rating'] 

class AssignForm(ModelForm):
    class Meta:
        model=AssignTable
        fields=['TASKID','EmployeeID','STATUSID']               
                
                
class AttendaceForm(ModelForm):
    class Meta:
        model=AttendanceTable
        fields=['EmployeeID','status']      
        
class ReportTaskIssueform(ModelForm):
    class Meta:
        model=ReportTable
        fields=['Report','EmployeeID','TASKID','Status']         
        
        
class ManagerForm(ModelForm):
    class Meta:
        model=ManagerTable
        fields=['name','Gender','Qualification','age','Email','Phone','LOGINID']               