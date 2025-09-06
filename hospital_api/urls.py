from django.urls import path
from hospital_api import views


urlpatterns = [
    path('', views.OverView, name='OverView_endpoints'),
]