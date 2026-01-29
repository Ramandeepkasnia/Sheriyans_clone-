from django.shortcuts import render, get_object_or_404
from .models import Course
from django.contrib.auth.decorators import login_required


def home(request):
    courses = Course.objects.filter(is_active=True)
    return render(request, "home.html", {"courses": courses})







def course_list(request):
    courses = Course.objects.filter(is_active=True)
    return render(
        request,
        "courses/course_list.html",
        {"courses": courses}
    )


def course_detail(request, slug):
    course = get_object_or_404(
        Course,
        slug=slug,
        is_active=True
    )
    return render(
        request,
        "courses/course_detail.html",
        {"course": course}
    )




@login_required(login_url="signin")
def enroll_course(request, slug):
    course = get_object_or_404(Course, slug=slug)
    return render(request, "courses/enroll.html", {"course": course})
