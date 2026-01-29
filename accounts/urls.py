from django.urls import path
from .views import signin, logout_user,signup

urlpatterns = [
    path("signin/", signin, name="signin"),
    path("signup/",signup, name="signup"),
    path("logout/", logout_user, name="logout"),

]
