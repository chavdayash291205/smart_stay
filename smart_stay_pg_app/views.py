from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import UserInfo
from django.db.models import Q
from django.shortcuts import render
# Create your views here.
# views.py


def home(request):
    return render(request, 'index.html')

def registration(request):
    return render(request,'registration.html')

def login(request):
    if request.method == "POST":
        user_nameuser_name = request.POST.get("loginUsername")
        password = request.POST.get("loginPassword")

        user = UserInfo.objects.filter(
            Q(user_name=user_nameuser_name) | Q(email=user_nameuser_name),
            user_password=password
        ).first()

        if user:
            request.session['user_id'] = user.id
            request.session['user_name'] = user.user_name
            return redirect('admin.html')
        else:
            return render(request,'login.html',{'error':'Invalid Username/Email or Password'})

    return render(request, 'login.html')
    # return render(request,'login.html')

def registration(request):
    if request.method == "POST":
        user_name = request.POST.get('username')
        contact_no = request.POST.get('contact_no')
        email = request.POST.get('email')
        aadhar = request.POST.get('aadhar')
        password = request.POST.get('password')

        if UserInfo.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('registration')

        if UserInfo.objects.filter(user_name=user_name).exists():
            messages.error(request, "User Name Alrady Taken!")
            return redirect('registration')

        user = UserInfo(
            user_name=user_name,
            contact_no=contact_no,
            email=email,
            id_number=aadhar,
        )

        user.set_password(password)   
        user.save()       

        messages.success(request,"Registration Sucessfully!")
        return redirect('login')
    return render(request, 'registration.html')



def user_panel(request):
    return render(request, 'user.html')