from django.contrib import redirects
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View
from django.utils import timezone

from .forms import *

from .models import *

# Create your views here.

# ===============================ADMINISTRATION==========================

class LoginPage(View):
    def get(self,request):
        return render(request,'Administration/loginpage.html')
    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')
        try:
            obj = LoginTable.objects.get(username=username,password=password)
            request.session['user_id'] = obj.id
            if obj.usertype == 'admin':
                return HttpResponse('''<script>alert("Login successfull");window.location='AdminHome'</script>''')
            elif obj.usertype == 'Employee':
                            return HttpResponse('''<script>alert("Login successfull");window.location='EmployeeHomepage'</script>''') 
            elif obj.usertype == 'Manager':
                return HttpResponse('''<script>alert("Login successfull");window.location='MangerHomePage'</script>''')            
        except LoginTable.DoesNotExist:
             return HttpResponse('''<script>alert("invalid credtionals");window.location='/'</script>''')

class AdminHome(View):
    def get(self,request):
        return render(request,'Administration/AdminHome.html')
    
class ViewEmploye(View):
    def get(self,request):
        c=EmployeeTable.objects.all()
        return render(request,'Administration/viewemployes.html',{'Employe':c})
    
    
class ViewFeedback(View):
    def get(self,request):
        c=FeedbackTable.objects.all()
        return render(request,'Administration/viewfeedback.html',{'Feedback':c})


class AddManager(View):
    def get(self,request):
        return render(request,'Administration/Addmanager.html')
    def post(self,request):
        c=ManagerForm(request.POST)
        if c.is_valid():
            reg=c.save(commit=False)
            c=LoginTable.objects.create(username=reg.Email,password=request.POST['password'],usertype='Manager')
            reg.LOGINID=c
            reg.save()
            return redirect('/ViewManager')      
   
   
      
    
class ViewManager(View):
    def get(self,request):
        c=ManagerTable.objects.all()
        return render(request,'Administration/viewmanager.html',{'manager':c}) 
    
    
class ComplaintView(View):     
    def get(self,request):
        c=ComplaintTable.objects.all()
        return render(request,'Administration/viewcomplaints_and_sendReply.html',{'Complaint':c})
    
class SendReply(View):
    def post(self,request,id):
        b=ComplaintTable.objects.get(id=id)
        c=ComplaintForms(request.POST,instance=b)
        if c.is_valid():
            c.save()
            return redirect('/ComplaintView')  
    
    
# =================================EMPLOYEE===================================================

class SendComplaint(View):
    def get(self,request):
        c=ComplaintTable.objects.all()
        return render(request,'Employee/complaintbox.html',{'Viewcomplaint':c})    

class SendComplaints(View):
    def post(self,request):
        c=SendComplaintForm(request.POST)
        if c.is_valid():
            reg=c.save(commit=False)
            c=EmployeeTable.objects.get(LOGINID_id=request.session['user_id'])
            reg.EmployeeID=c
            reg.save()
            return redirect('/SendComplaint')
    
    
    
class EmployeeHomepage(View):
    def get(self,request):
        return render(request,'Employee/EmployeeHome.html')
    
class SendFeedback(View):
    def get(self,request):
        return render(request,'Employee/sendfeedback.html')
    def post(self,request):
        c=FeedbackForm(request.POST)
        if c.is_valid():
            reg=c.save(commit=False)
            c=EmployeeTable.objects.get(LOGINID_id=request.session['user_id'])
            reg.EmployeeID=c
            reg.save()
            return redirect('/EmployeeHomepage')
      
    
class MarkAttendence(View):
    def get(self, request):
        emp = EmployeeTable.objects.get(LOGINID_id=request.session['user_id'])
        i = AttendanceTable.objects.filter(EmployeeID=emp).last()
        if not i:
            i = AttendanceTable.objects.create(
                EmployeeID=emp,
                status="pending"
            )
        return render(request, 'Employee/markattendence.html', {'i': i})

    def post(self,request):
        c=AttendaceForm(request.POST)
        if c.is_valid():
            reg=c.save(commit=False)
            c=EmployeeTable.objects.get(LOGINID_id=request.session['user_id'])
            reg.EmployeeID=c
            reg.save()
            return redirect('/MarkAttendence')


class checkin(View):
    def post(self, request, id):
        c = AttendanceTable.objects.get(id=id)

        if c.status == "pending":
            c.checkin = timezone.now()
            c.status = "checkin"
            c.save()

        return redirect('/MarkAttendence')


class checkout(View):
    def post(self, request, id):
        c = AttendanceTable.objects.get(id=id)

        if c.status == "checkin":
            c.checkout = timezone.now()
            c.status = "checkout"
            c.save()

        return redirect('/MarkAttendence')
    
class ViewTask(View):
    def get(self,request):
        c=AssignTable.objects.filter(EmployeeID__LOGINID__id=request.session['user_id'])
        return render(request,'Employee/viewtask.html',{'Task':c})
    
# class TaskIssueReport(View):
#     def get(self, request):
#         employee = EmployeeTable.objects.get(LOGINID_id=request.session['user_id'])
#         d = AssignTable.objects.filter(EmployeeID=employee)
#         c = TaskTable.objects.filter(assigntable__EmployeeID=employee)
#         return render(request, 'Employee/viewtaskissueandreply.html', {
#             'viewtask': c,
#             'task': d
#         })    
#     def post(self, request):
#         c = ReportTaskIssueform(request.POST)
#         if c.is_valid():
#             reg = c.save(commit=False)
#             employee = EmployeeTable.objects.get(LOGINID_id=request.session['user_id'])
#             reg.EmployeeID = employee
#             TaskId= TaskTable.objects.get(id=request.POST.get('TASKID'))
#             reg.TASKID = TaskId
#             reg.save()
#             a=AssignTable.objects.get(TASKID_id=TaskId)
#             a.STATUSID=reg
#             a.save()
#             return redirect('/MarkAttendence') 

class TaskIssueReport(View):
    def get(self, request):
        employee = EmployeeTable.objects.get(
            LOGINID_id=request.session['user_id']
        )

        d = AssignTable.objects.filter(EmployeeID=employee)
        c = TaskTable.objects.filter(assigntable__EmployeeID=employee)

        return render(request, 'Employee/viewtaskissueandreply.html', {
            'viewtask': c,
            'task': d
        })

    def post(self, request):
        c = ReportTaskIssueform(request.POST)

        if c.is_valid():
            reg = c.save(commit=False)

            employee = EmployeeTable.objects.get(
                LOGINID_id=request.session['user_id']
            )

            reg.EmployeeID = employee

            TaskId = TaskTable.objects.get(
                id=request.POST.get('TASKID')
            )

            reg.TASKID = TaskId
            reg.save()

            a = AssignTable.objects.get(
                TASKID=TaskId,
                EmployeeID=employee
            )

            a.STATUSID = reg
            a.save()

            return redirect('/TaskIssueReport')
              
class status(View):
    def post(self, request, id):
        c = AssignTable.objects.get(id=id)

        a=ReportTable.objects.filter(TASKID=c.TASKID).update(
            Status=request.POST.get('Status')
        )
      
     
        c.save()

        return redirect('/TaskIssueReport')  
    
# ==================================MANAGER============================================

class AddTask(View):
    def get(self,request):
        c=TaskTable.objects.all()
        return render(request,'Manager/AddTask.html',{'Tasks':c})
    def post(self,request):
        c=TaskForm(request.POST)
        if c.is_valid():
            c.save()
            return redirect('/AddTask') 
       
    
    
class AssignTask(View):
    def get(self, request):
        c = TaskTable.objects.all()
        f = EmployeeTable.objects.all()
        assigned = AssignTable.objects.select_related(
            'TASKID', 'EmployeeID'
        ).all()
        return render(request, 'Manager/Assigntask.html', {
            'task': c,
            'employee': f,
            'assigned': assigned
        })
    def post(self, request):
        c = AssignForm(request.POST)
        if c.is_valid():
            c.save()
            return redirect('/AssignTask')
        return redirect('/AssignTask')
        
 
    
    
class ViewComplaintReply(View):
    def get(self,request):
        c=ComplaintTable.objects.all()
        return render(request,'Manager/complaintmanagement.html',{'Complaint':c})  
  
    
class EmployeeRegistration(View):
    def get(self,request):
        c=EmployeeTable.objects.all()
        return render(request,'Manager/EmployeeRegistration.html',{'Employee':c})
    def post(self,request):
        c=EmployeeForm(request.POST)
        if c.is_valid():
            reg=c.save(commit=False)
            c=LoginTable.objects.create(username=reg.Email,password=request.POST['password'],usertype='Employee')
            reg.LOGINID=c
            reg.save()
            return redirect('/EmployeeRegistration')



      
    
class MangerHomePage(View):
    def get(self,request):
        return render(request,'Manager/ManagerHome.html')  
    
class TaskStatus(View):
    def get(self, request):
        c = ReportTable.objects.select_related(
            'EmployeeID',
            'TASKID'
        ).all()

        return render(
            request,
            'Manager/taskstatus-report.html',
            {'Reports': c}
        ) 
    
    
class ProfileUpdate(View):
    def get(self,request):
        return render(request,'Manager/updateprofile.html')  
    
    
class ViewAttendance(View):
    def get(self,request):
        c=AttendanceTable.objects.all()
        return render(request,'Manager/Viewattendence.html',{'Attendance':c})                                            