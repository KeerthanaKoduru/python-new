from django.urls import path 

from . import views 

 

urlpatterns = [ 

    path('dashboard/', views.dashboard, name='dashboard'), 

    path('admin-page/', views.admin_page, name='admin_page'), 

] 