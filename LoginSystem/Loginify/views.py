from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import UserDetails

def hello_world(request):
    return HttpResponse("Hello, world!")

def signup_view(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        email = request.POST.get('email')
        pword = request.POST.get('password')

        if UserDetails.objects.filter(Email=email).exists():
            return render(request, 'Loginify/signup.html', {'error': 'Email already exists.'})
        
        if UserDetails.objects.filter(Username=uname).exists():
            return render(request, 'Loginify/signup.html', {'error': 'Username already exists.'})

        new_user = UserDetails.objects.create(Username=uname, Email=email, Password=pword)
        new_user.save()
        
        return redirect('login')

    return render(request, 'Loginify/signup.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        pword = request.POST.get('password')

        try:
            user = UserDetails.objects.get(Email=email, Password=pword)
            return render(request, 'Loginify/success.html', {'username': user.Username})
        except UserDetails.DoesNotExist:
            return render(request, 'Loginify/login.html', {'error': 'Invalid email or password.'})

    return render(request, 'Loginify/login.html')

def user_list(request):
    users = UserDetails.objects.all()
    return render(request, 'Loginify/user_list.html', {'users': users})

def user_detail(request):
    user_email = request.GET.get('email')
    user = None
    if user_email:
        try:
            user = UserDetails.objects.get(Email=user_email)
        except UserDetails.DoesNotExist:
            pass
            
    return render(request, 'Loginify/user_detail.html', {'user': user})

def user_update(request):
    email = request.GET.get('email')
    user_to_update = None
    
    if email:
        try:
            user_to_update = UserDetails.objects.get(Email=email)
        except UserDetails.DoesNotExist:
            return render(request, 'Loginify/user_update.html', {'error': 'User not found.'})

    if request.method == 'POST':
        original_username = request.POST.get('username_pk')
        new_email = request.POST.get('email')
        new_password = request.POST.get('password')
        
        try:
            user = UserDetails.objects.get(Username=original_username)
            user.Email = new_email
            user.Password = new_password 
            user.save()
            return redirect('user_list')
        except UserDetails.DoesNotExist:
             return render(request, 'Loginify/user_update.html', {'error': 'User not found during update.'})

    return render(request, 'Loginify/user_update.html', {'user': user_to_update})


def user_delete(request):
    email = request.GET.get('email') 
    user_to_delete = None

    if email:
        try:
            user_to_delete = UserDetails.objects.get(Email=email)
        except UserDetails.DoesNotExist:
            return render(request, 'Loginify/user_delete_confirm.html', {'error': 'User not found.'})

    if request.method == 'POST':
        try:
            user_to_delete = UserDetails.objects.get(Email=email)
            user_to_delete.delete()
            return redirect('user_list')
        except UserDetails.DoesNotExist:
            return render(request, 'Loginify/user_delete_confirm.html', {'error': 'User not found.'})
    
    return render(request, 'Loginify/user_delete_confirm.html', {'user': user_to_delete})