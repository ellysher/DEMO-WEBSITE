from django.shortcuts import render

# Create your views here.
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect("homepage")
        else:
            messages.error(request, "Invalid credentials or you do not have admin access.")

    return render(request, "adminpanel/login.html")

@login_required
def admin_logout(request):
    logout(request)
    return redirect("admin_login")
