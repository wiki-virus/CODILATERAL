from django.contrib import admin
from django.urls import path
from hackathon import views
from hackathon.views import toggle_dark_mode

urlpatterns = [
    path('', views.home,name='home'),
    path('search/', views.search, name='search'),
    path('trends/', views.trends, name='trends'),  # Maps /trends/ to the trends view
    path('about/', views.about, name='about2'),
    path("toggle-dark-mode/", toggle_dark_mode, name="toggle_dark_mode"),

]
