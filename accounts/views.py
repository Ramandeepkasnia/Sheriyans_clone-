from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
# Create your views here.


def signin(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, username=email, password=password)

        if user:
            login(request, user)

            # redirect to requested page if exists
            next_url = request.GET.get("next")
            if next_url:
                return redirect(next_url)

            return redirect("home")

        return render(request, "signin.html", {
            "error": "Invalid email or password"
        })

    return render(request, "signin.html")

def signup(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
            return render(request, "signup.html", {
                "error": "Email already registered"
            })

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=name
        )
        login(request, user)
        return redirect("home")

    return render(request, "signup.html")

def logout_user(request):
    logout(request)
    return redirect("home")
