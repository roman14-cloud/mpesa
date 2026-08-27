from django.urls import path
from .import views


urlpatterns=[
    path("",views.index,name="index"),
    path('pay/',views.pay_now,name="pay"),
    path('callback/',views.callback,name="callback")

]