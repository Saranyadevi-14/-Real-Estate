from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


app_name = 'propertyapp'


urlpatterns = [
path('', views.home, name='home'),
path('dashboard/', views.dashboard, name='dashboard'),
path('properties/', views.property_list, name='property_list'),
path('blog/', views.blog_list, name='blog_list'),
path('profile/', views.profile, name='profile'),
path('about/', views.about, name='about'),

path('add-property/', views.add_property, name='add_property'),
path('my-properties/', views.my_properties, name='my_properties'),
path('edit-property/<int:pk>/', views.edit_property, name='edit_property'),
path('delete-property/<int:pk>/', views.delete_property, name='delete_property'),


path('search/', views.search_properties, name='search_properties'),
path('property/<int:pk>/', views.property_detail, name='property_detail'),
path('enquiry/<int:pk>/', views.send_enquiry, name='send_enquiry'),


path('admin/properties/', views.admin_properties, name='admin_properties'),
path('approve/<int:pk>/', views.approve_property, name='approve_property'),
path('reject/<int:pk>/', views.reject_property, name='reject_property'),

path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),
path('register/', views.register_view, name='register'),

path(
    "password-reset/",
    auth_views.PasswordResetView.as_view(
        template_name="registration/password_reset_form.html",
        email_template_name="registration/password_reset_email.html",
        subject_template_name="registration/password_reset_subject.txt",
        success_url="/password-reset/done/"
    ),
    name="password_reset",
),


path("password-reset/done/",
         auth_views.PasswordResetDoneView.as_view(
             template_name="registration/password_reset_done.html"
         ),
         name="password_reset_done"),

path("reset/<uidb64>/<token>/",
         auth_views.PasswordResetConfirmView.as_view(
             template_name="registration/password_reset_confirm.html",
             success_url="/reset/done/"
         ),
         name="password_reset_confirm"),

path("reset/done/",
         auth_views.PasswordResetCompleteView.as_view(
             template_name="registration/password_reset_complete.html"
         ),
         name="password_reset_complete"),
]