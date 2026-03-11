from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import PerfilUsuario, Documento

# -------------------------------
# Subida de documentos
# -------------------------------
def upload_document(request):
    if request.method == "POST":
        tipo = request.POST.get("tipoDocumento")
        archivo = request.FILES.get("documento")

        if not archivo:
            messages.error(request, "Debe seleccionar un archivo.")
            return redirect("cargar_documentos")

        if archivo.size > 5 * 1024 * 1024:
            messages.error(request, "El archivo supera el tamaño máximo de 5MB.")
            return redirect("cargar_documentos")

        Documento.objects.create(
            usuario=request.user,
            tipo_documento=tipo,
            archivo=archivo
        )

        messages.success(request, "Documento subido exitosamente.")
        return redirect("cargar_documentos")

    return redirect("cargar_documentos")


# -------------------------------
# Home
# -------------------------------
def home_view(request):
    return render(request, "home.html")


# -------------------------------
# Registro
# -------------------------------
def register_view(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")
        rol = request.POST.get("rol")

        if password != password2:
            messages.error(request, "Las contraseñas no coinciden.")
            return render(request, "login.html")

        if User.objects.filter(username=email).exists():
            messages.error(request, "Este correo ya está registrado.")
            return render(request, "login.html")

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )
        user.first_name = nombre
        user.save()

        PerfilUsuario.objects.create(user=user, rol=rol)

        messages.success(request, "Registro exitoso. Inicie sesión con sus credenciales.")
        return redirect("login")

    return render(request, "login.html")


# -------------------------------
# Login
# -------------------------------
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        rol = request.POST.get("rol")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            perfil = getattr(user, "perfil", None)
            if perfil and perfil.rol == rol:
                login(request, user)

                if rol == "admin":
                    return redirect("admin_dashboard")
                else:
                    return redirect("aprendiz_dashboard")
            else:
                messages.error(request, "El rol seleccionado no coincide con el usuario.")
        else:
            messages.error(request, "Correo o contraseña incorrectos.")

    return render(request, "login.html")


# -------------------------------
# Dashboards
# -------------------------------
def admin_dashboard(request):
    return render(request, "admin_dashboard.html")

@login_required
def aprendiz_dashboard(request):
    return redirect("cargar_documentos")


# -------------------------------
# Logout
# -------------------------------
def logout_view(request):
    logout(request)
    messages.success(request, "Sesión cerrada exitosamente.")
    return redirect("login")


# -------------------------------
# Cargar Documentos (formulario)
# -------------------------------
@login_required
def cargar_documentos(request):
    documentos = Documento.objects.filter(usuario=request.user)
    return render(request, "cargar_documentos.html", {"documentos": documentos})