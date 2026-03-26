from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import UserDetail

# Create your views here.
def login_user(request):
    if request.method == 'GET':
        if request.user.is_authenticated:
            return redirect('core:dashboard')


        return render(request, 'login.html')
    else:
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('core:dashboard')
        

def logout_user(request):
    if request.method == 'POST':
        logout(request)
        return redirect('authentication:login_user')


def register_user(request):
    if request.method == 'GET':
        return render(request, 'register.html')
    else:
        first_name = request.POST['firstname']
        last_name = request.POST['lastname']
        middle_name = request.POST['middlename']
        birthday = request.POST['birthday']
        gender = request.POST['gender']
        address = request.POST['address']
        contactno = request.POST['contactno']
        username = request.POST['username']
        password = request.POST['password']
        confirmpassword = request.POST['confirmpassword']

        # check user if exists
        user = User.objects.filter(username=username)

        if user.exists():
            messages.info(request, "Username already taken!")
            return redirect('authentication:register_user')
        
        # check if passwords do not match
        if password.strip() != confirmpassword.strip():
            messages.error(request, "Passwords do not match!")
            return redirect('authentication:register_user')
        
        new_user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
        )

        new_user.set_password(password)
        new_user.save()

        UserDetail.objects.create(
            user=new_user,
            middle_name=middle_name,
            address=address,
            birthdate=birthday,
            gender=gender,
            contactno=contactno,
        )

        messages.success(request, "Account successfully created.")
        return redirect('authentication:login_user')

