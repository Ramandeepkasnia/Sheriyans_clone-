from django.urls import path
from .views import course_list, course_detail,enroll_course

urlpatterns = [
    path("", course_list, name="courses"),
    path("<slug:slug>/", course_detail, name="course_detail"),
    path("<slug:slug>/enroll/",enroll_course,name="enroll_course")
]
