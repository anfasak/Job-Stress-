from django.db import models

# Create your models here.
class LoginTable(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    password=models.CharField(max_length=100, null =True, blank=True)
    usertype=models.CharField(max_length=100, null=True, blank=True)
    
class EmployeeTable(models.Model):
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    Name=models.CharField(max_length=100,null=True,blank=True)
    PhoneNumber=models.IntegerField(null=True,blank=True)
    Email=models.EmailField(max_length=100,null=True,blank=True)
    Gender=models.CharField(max_length=100,null=True,blank=True)    
    
class ComplaintTable(models.Model):
    EmployeeID=models.ForeignKey(EmployeeTable,on_delete=models.CASCADE,null=True,blank=True)
    Complaint=models.CharField(max_length=100,null=True,blank=True)
    Description=models.CharField(max_length=100,null=True,blank=True)
    Date=models.DateTimeField(auto_now_add=True,null=True,blank=True)
    Reply=models.CharField(max_length=100,null=True,blank=True)
    
    
class FeedbackTable(models.Model):
    EmployeeID=models.ForeignKey(EmployeeTable,on_delete=models.CASCADE,null=True,blank=True)
    Rating=models.IntegerField(null=True,blank=True)            
    feedback=models.CharField(max_length=100,null=True,blank=True)
    Date=models.DateTimeField(auto_now_add=True,null=True,blank=True)
    
class ManagerTable(models.Model):
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    age=models.IntegerField(null=True,blank=True)
    Qualification=models.CharField(max_length=100,null=True,blank=True)
    name=models.CharField(max_length=100,null=True,blank=True)
    Gender=models.CharField(max_length=100,null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True)
    Phone=models.IntegerField(null=True,blank=True)

class TaskTable(models.Model):
    Description=models.CharField(max_length=100,null=True,blank=True)
    Task=models.CharField(max_length=100,null=True,blank=True)
    Date=models.DateTimeField(auto_now_add=True,null=True,blank=True)
    Priority=models.CharField(max_length=100,null=True,blank=True)
    EmployeeID=models.ForeignKey(EmployeeTable,on_delete=models.CASCADE,null=True,blank=True)
    
        
class ReportTable(models.Model):
    Report=models.CharField(max_length=100,null=True,blank=True)
    EmployeeID=models.ForeignKey(EmployeeTable,on_delete=models.CASCADE,null=True,blank=True)
    TASKID=models.ForeignKey(TaskTable,on_delete=models.CASCADE,null=True,blank=True)
    Date=models.DateTimeField(auto_now_add=True,null=True,blank=True)
    Status=models.CharField(max_length=100,null=True,blank=True)

class AssignTable(models.Model):
    TASKID=models.ForeignKey(TaskTable,on_delete=models.CASCADE,null=True,blank=True)
    EmployeeID=models.ForeignKey(EmployeeTable,on_delete=models.CASCADE,null=True,blank=True)
    Date=models.DateField(auto_now_add=True,null=True,blank=True)
    STATUSID=models.ForeignKey(ReportTable,on_delete=models.CASCADE,null=True,blank=True)
    
    
    

    
class AttendanceTable(models.Model):
    EmployeeID = models.ForeignKey(
        EmployeeTable,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    checkin = models.DateTimeField(null=True, blank=True)
    checkout = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=100, null=True, blank=True)