from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.StudentViews, name='StudentViews'),
    path('enrollment/', views.EnrollmentViews, name='EnrollmentViews'),
    path('payment/', views.PaymentViews, name='PaymentViews'),
    path('address/', views.AddressViews, name='AddressViews'),
    # ACCOUNTS
    path('register/', views.register_user, name='register_user'),
    path('', views.login_user, name='login_user'),
    path('logout/', views.logout_user, name='logout_user'),
    path('dashboard/', views.dashboard, name='dashboard'),
]