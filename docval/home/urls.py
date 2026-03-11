from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('aprendiz_dashboard/', views.aprendiz_dashboard, name='aprendiz_dashboard'),
    path('cargar_documentos/', views.cargar_documentos, name='cargar_documentos'),
    path('upload_document/', views.upload_document, name='upload_document'),
]