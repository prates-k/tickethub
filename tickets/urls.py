from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='tickets/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    path('', views.redirect_dashboard, name='home'),
    path('cliente/', views.client_dashboard, name='client_dashboard'),
    path('tecnico/', views.tech_dashboard, name='tech_dashboard'),
    path('chamado/novo/', views.create_ticket, name='create_ticket'),
    
    path('chamado/<int:pk>/', views.ticket_detail, name='ticket_detail'),
    path('chamado/<int:pk>/assumir/', views.assume_ticket, name='assume_ticket'),
    path('chamado/<int:pk>/concluir/', views.close_ticket, name='close_ticket'),
]