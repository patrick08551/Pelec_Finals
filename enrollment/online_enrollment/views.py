from django.shortcuts import render, redirect
from .models import Student, Enrollment, Address, Payment

def StudentViews(request):
    m1 = Student.objects.all()
    return render(request, 'Student.html',{'form': m1})
    # if request.method == 'POST':
    #     m1 = Student(request.POST)
    #     if m1.is_valid():
    #         m1.save()
    #         return redirect('success')
    # else:
    #     m1 = Student()
    # return render(request,'Student.html', {'form': m1})

def EnrollmentViews(request):
    m2 = Enrollment.objects.all()
    return render(request, 'Enrollment.html',{'form': m2})

def PaymentViews(request):
    m3 = Payment.objects.all()
    return render(request, 'Payment.html',{'form': m3})

def AddressViews(request):
    m4 = Address.objects.all()
    return render(request, 'Address.html',{'form': m4})

# ACCOUNTS
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required

# Create your views here.
def register_user(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! You can now login')
            return redirect('login_user')
        else:
            messages.error(request,'Please correct the errors below.')
    
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_user(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid username or password')
        else:
            messages.error(request, 'Invalid Input')
    else:
        form = AuthenticationForm()
    return render(request,'login.html', {'form':form})

def logout_user(request):
    logout(request)
    messages.info(request, 'You have been logout')
    return redirect('login_user')

@login_required(login_url='login_user')
def dashboard(request):
    return render(request, 'dashboard.html')