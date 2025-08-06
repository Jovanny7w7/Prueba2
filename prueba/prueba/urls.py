"""
URL configuration for prueba project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from inicio import views
from registros import views as views_registros
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views_registros.registros, name="Principal"),
    path('contacto/', views_registros.contacto, name="Contacto"),
    path('formulario/', views.formulario, name="Formulario"),
    path('ejemplo/', views.ejemplo, name="Ejemplo"),
    path('registrar/', views_registros.registrar, name="Registrar"), 
    path('comentario/', views_registros.comentario, name="Comentario"),
    path('eliminarComentario/<int:id>/',views_registros.eliminarComentarioContacto,name='Eliminar'),
    path('formEditarComentario/<int:id>/',views_registros.consultarComentarioIndividual,name='ConsultaIndividual'),
    path('editarComentario/<int:id>/',views_registros.editarComentarioContacto,name='Editar'),
    path('consultar1', views_registros.consultar1, name="consultas"),
    path('consultar2', views_registros.consultar2, name="consultas"),
    path('consultar3', views_registros.consultar3, name="consultas"),
    path('consultar4', views_registros.consultar4, name="consultas"),
    path('consultar5', views_registros.consultar5, name="consultas"),
    path('consultar6', views_registros.consultar6, name="consultas"),
    path('consultar7', views_registros.consultar7, name="consultas"),
    path('consultarcomentariocontacto1', views_registros.consultarcomentariocontacto1, name="consultas"),
    path('consultarcomentariocontacto2', views_registros.consuconsultarcomentariocontacto2, name="consultas"),
    path('consultarcomentariocontacto3', views_registros.consuconsultarcomentariocontacto3, name="consultas"),
     path('consultarcomentariocontacto4', views_registros.consuconsultarcomentariocontacto4, name="consultas"),
     path('consultarcomentariocontacto5', views_registros.consuconsultarcomentariocontacto5, name="consultas"),
   



     
]


if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, 
            document_root=settings.MEDIA_ROOT)