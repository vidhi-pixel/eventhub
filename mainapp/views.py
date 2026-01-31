from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth import logout
from .models import Vendor, Customer



def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # ROLE CHECK (NO SUPERUSER)
            if Vendor.objects.filter(user=user).exists():
                return redirect('vendor_dashboard')

            elif Customer.objects.filter(user=user).exists():
                return redirect('customer_dashboard')

            else:
                messages.error(request, "User role not found")
                return redirect('login')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        role = request.POST['role']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # SAVE IN SEPARATE TABLE
        if role == 'vendor':
            Vendor.objects.create(user=user)
        elif role == 'customer':
            Customer.objects.create(user=user)

        messages.success(request, "Registration successful. Please login.")
        return redirect('login')

    return render(request, 'register.html')




def home(request):
    return render(request, 'home.html')






@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')
from django.contrib.auth.decorators import login_required

@login_required
def vendor_dashboard(request):
    return render(request, 'vendor_dashboard.html')

@login_required
def customer_dashboard(request):
    return render(request, 'customer_dashboard.html')

def logout_user(request):
    logout(request)
    return redirect('login')

def events(request):
    return render(request, 'events.html')

def companies(request):
    return render(request, 'companies.html')

def rentals(request):
    return render(request, 'rentals.html')

def blogs(request):
    return render(request, 'blogs.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def test(request):
    return render(request,'test.html')