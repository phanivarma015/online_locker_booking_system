"""
URL configuration for online_locker_booking_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from online_locker_booking_systemapp import views

from  django.conf import settings
from  django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('about', views.about, name='about'),
    path('contact', views.contact, name='contact'),

    path('vendor_blog', views.vendor_blog, name='vendor_blog'),
    path('view_blog', views.view_blog, name='view_blog'),
    path('vendor_blog_details', views.vendor_blog_details, name='vendor_blog_details'),
    path('delete_blog/<int:id>', views.delete_blog, name='delete_blog'),

    path('vendor_register', views.vendor_register, name='vendor_register'),
    path('customer_register', views.customer_register, name='customer_register'),

    path('customer_login', views.customer_login, name='customer_login'),
    path('admin_login', views.admin_login, name='admin_login'),
    path('vendor_login', views.vendor_login, name='vendor_login'),

    path('customer_home', views.customer_home, name='customer_home'),
    path('admin_home', views.admin_home, name='admin_home'),
    path('vendor_home', views.vendor_home, name='vendor_home'),


    path('admin_logout', views.admin_logout, name='admin_logout'),
    path('customer_logout', views.customer_logout, name='customer_logout'),
    path('vendor_logout', views.vendor_logout, name='vendor_logout'),

    path('admin_change_password', views.admin_change_password, name='admin_change_password'),
    path('customer_change_password', views.customer_change_password, name='customer_change_password'),
    path('vendor_change_password', views.vendor_change_password, name='vendor_change_password'),

    path('contact_details', views.contact_details, name='contact_details'),
    path('customer_details', views.customer_details, name='customer_details'),
    path('vendor_details', views.vendor_details, name='vendor_details'),

    path('customer_profile', views.customer_profile, name='customer_profile'),
    path('edit_customer_profile/<int:id>', views.edit_customer_profile, name='edit_customer_profile'),
    path('update_customer_profile', views.update_customer_profile, name='update_customer_profile'),
    path('vendor_profile', views.vendor_profile, name='vendor_profile'),
    path('edit_vendor_profile/<int:id>', views.edit_vendor_profile, name='edit_vendor_profile'),
    path('update_vendor_profile', views.update_vendor_profile, name='update_vendor_profile'),

    path('accept_customers/<int:id>', views.accept_customers, name='accept_customers'),
    path('reject_customers/<int:id>', views.reject_customers, name='reject_customers'),
    path('accept_vendors/<int:id>', views.accept_vendors, name='accept_vendors'),
    path('reject_vendors/<int:id>', views.reject_vendors, name='reject_vendors'),
    path('accept_customer_lockers/<int:id>', views.accept_customer_lockers, name='accept_customer_lockers'),
    path('reject_customer_lockers/<int:id>', views.reject_customer_lockers, name='reject_customer_lockers'),

    path('add_notifications', views.add_notifications, name='add_notifications'),
    path('view_notifications', views.view_notifications, name='view_notifications'),

    path('customer_view_notifications', views.customer_view_notifications, name='customer_view_notifications'),
    path('vendor_view_notifications', views.vendor_view_notifications, name='vendor_view_notifications'),

    path('add_locker', views.add_locker, name='add_locker'),
    path('view_locker', views.view_locker, name='view_locker'),
    path('view_all_lockers', views.view_all_lockers, name='view_all_lockers'),
    path('book/<int:id>', views.book, name='book'),
    path('view_customer_lockers', views.view_customer_lockers, name='view_customer_lockers'),
    path('view_vendor_bookings/<int:id>', views.view_vendor_bookings, name='view_vendor_bookings'),
    path('return_locker/<int:id>', views.return_locker, name='return_locker'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
