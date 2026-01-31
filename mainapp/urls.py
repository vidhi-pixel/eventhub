
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('vendor-dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('customer-dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('', views.home, name='home'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('logout/', views.logout_user, name='logout'),
    path('events/', views.events, name='events'),
    path('companies/', views.companies, name='companies'),
    path('rentals/', views.rentals, name='rentals'),
    path('blogs/', views.blogs, name='blogs'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

]