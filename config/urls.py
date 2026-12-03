from django.contrib import admin
from django.urls import path
from usuarios import views as usuarios_views
from tierras import views as tierras_views
from incidencias import views as incidencias_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Rutas de Autenticación
    path('login/', usuarios_views.login_view, name='login'),
    path('logout/', usuarios_views.logout_view, name='logout'),
    
    # Rutas de la App
    path('', usuarios_views.home, name='home'),
    path('tierras/', tierras_views.lista_tierras, name='lista_tierras'),
    path('productores/', usuarios_views.lista_productores, name='lista_productores'),
    path('incidencias/', incidencias_views.lista_incidencias, name='lista_incidencias'),
]