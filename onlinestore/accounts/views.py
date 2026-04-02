from django.shortcuts import render, redirect

# a module that will send the python text as html content text
from django.http import HttpResponse, JsonResponse, FileResponse
from django.contrib.auth import login, authenticate
from django.contrib import messages
from accounts.models import User
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.decorators import (
    api_view,
    permission_classes,
    authentication_classes,
)

# importing authentication class and permission class to disable authentication
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated


def index(request):
    return render(request, "index.html")


# creating django python signup function for account user model table
def signup_view(request):
    if request.method == "POST":
        email = request.POST["email"]
        username = request.POST["username"]
        password = request.POST["password"]
        phone_number = request.POST["phone_number"]
        city = request.POST["city"]
        address = request.POST["address"]
        # create user object using the User model
        if not email or not password:
            messages.error(request, "email or password are not provided")
            return redirect("signup")
        # check if the user already exists or not
        if User.objects.filter(email=email).exists():
            messages.error(request, "email already registered")
            return redirect("signup")
        user = User.objects._create_user(
            email=email,
            username=username,
            password=password,
            phone_number=phone_number,
            city=city,
            address=address,
        )
        user.save()
        login(request, user)
        messages.success(request, "Signup successful. You are now logged in.")
        return redirect("index")
    return render(request, "signup.html")


# login python function takes html inputs and validates
def login_view(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        print("received email is  ", email)
        print("received password is ", password)
        user = authenticate(request, email=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful.")
            return redirect("index")
        else:
            messages.error(request, "Invalid email or password.")
            return redirect("login")
    return render(request, "login.html")


# HTTPRESPONSE
def hello(request):
    return HttpResponse("<h1><i> Hello World </i></h1>")


# JSONResponse
def sampleapi(request):
    data = {"name": "refrigerator", "price": 88000, "rating": 4.1}
    return JsonResponse(data)


# FileResponse
def image_display(request):
    image_path = "django-features.jpg"
    return FileResponse(open(image_path, "rb"), content_type="image/jpeg")


# dowload api for an image
def image_download(request):
    image_path = "django-features.jpg"
    response = FileResponse(open(image_path, "rb"), content_type="image/jpeg")
    # this is the part where we are disposing the file
    response["Content-Disposition"] = 'attachment; filename="image.jpg"'
    return response


# creating a view for login which returns the token of the logged in user
@api_view(["POST"])
@authentication_classes([])
@permission_classes([])
def token_login_view(request):
    email = request.data.get("email")
    password = request.data.get("password")
    user = authenticate(request, email=email, password=password)
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({"token": token.key})
    else:
        return Response({"error": "Invalid email or password."}, status=400)
