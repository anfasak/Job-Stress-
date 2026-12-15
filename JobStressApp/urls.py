from django.contrib import admin
from django.urls import include, path

from .views import *


urlpatterns = [
    
# ==========================ADMINISTRATION==========================================
    
    path("",LoginPage.as_view(), name='loginpage'),
    
    path("AdminHome",AdminHome.as_view(),name='AdminHome'),
    
    path("ViewEmploye",ViewEmploye.as_view(),name='viewemployes'),
    
    path("ViewFeedback",ViewFeedback.as_view(),name='viewfeedback'),
    
    path("ViewManager",ViewManager.as_view(),name='viewmanager'),
    
    path("ComplaintView",ComplaintView.as_view(),name='viewcomplaints_and_sendReply'),
    
    path("SendReply/<int:id>",SendReply.as_view(),name="SendReply"),
    
    path("AddManager/",AddManager.as_view(),name="Addmanager"),
    
    
# ==================================Employeee=================================================
    path("EmployeeHomepage",EmployeeHomepage.as_view(),name="EmployeeHome"),
    
    path("SendComplaint",SendComplaint.as_view(),name="complaintbox"),   
    
    path("SendComplaints",SendComplaints.as_view(),name="SendComplaints"),   
     
    
    path("SendFeedback",SendFeedback.as_view(),name="sendfeedback"),    
    
    path("MarkAttendence",MarkAttendence.as_view(),name="markattendence"),
    
        
    path("checkin/<int:id>",checkin.as_view(),name="checkin"),    
    path("checkout/<int:id>",checkout.as_view(),name="checkout"),    

    
    path("ViewTask",ViewTask.as_view(),name="viewtask"),    
    path("status/<int:id>",status.as_view(),name="status"),    

    
    path("TaskIssueReport",TaskIssueReport.as_view(),name="viewtaskissueandreply"),    
    
# ====================================MANAGER=====================================================

    path("AddTask",AddTask.as_view(),name="AddTask"),      
         
    path("AssignTask",AssignTask.as_view(),name="Assigntask"),      
    
    path("ViewComplaintReply",ViewComplaintReply.as_view(),name="complaintmanagement"),      
    
    path("EmployeeRegistration",EmployeeRegistration.as_view(),name="EmployeeRegistration"),      
    
    path("MangerHomePage",MangerHomePage.as_view(),name="ManagerHome"),      
    
    path("TaskStatus",TaskStatus.as_view(),name="taskstatus-report."),      
    
    path("ProfileUpdate",ProfileUpdate.as_view(),name="updateprofile"),      
    
    path("ViewAttendance",ViewAttendance.as_view(),name="Viewattendence"),      
       
]