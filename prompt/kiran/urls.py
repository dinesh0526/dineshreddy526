from django.urls import path
from kiran import views
urlpatterns=[
    path('/road2',views.pg),
    path('/road4',views.about),
]