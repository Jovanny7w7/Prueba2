from django.contrib import admin
from .models import Alumnos #Importa la clase definida en models
from .models import Comentario
from .models import ComentarioContacto
from django.utils.html import mark_safe


class AdministrarModelo(admin.ModelAdmin):
    readonly_fields=('created', 'updated')
    list_display=('matricula', 'nombre', 'carrera', 'turno','created')   #daremos formato a la tabla de alumnos separando en columnas
    search_fields=('matricula', 'nombre', 'carrera', 'turno')  #agregando un formulario de búsqueda
    date_hierarchy='created'    # agregando búsqueda por fecha
    list_filter=('carrera', 'turno')   # agregando filtro lateral solo para categorías (por ejemplo: carrera y turno)
    
    def  get_readonly_fields(self, request, obj= None):
        if request.user.groups.filter(name="Usuarios").exists():
            return ('created','updated','matricula','carrera','turno')
        
        elif request.user.groups.filter(name="EditarAlumnos").exists():
             return ('created','updated')

        else:
            return ('created','updated')

admin.site.register(Alumnos, AdministrarModelo)

class AdministrarComentarios(admin.ModelAdmin):
    list_display=('id', 'coment')
    search_fields=('id', 'created')
    date_hierarchy='created'
    readonly_fields=('created', 'id')
    def get_readonly_fields(self, request, obj=None):
     if request.user.groups.filter(name="GestorComentarios").exists():
        return ('created', 'alumno')  # ejemplo completo
     return ('created',)


   


admin.site.register(Comentario, AdministrarComentarios)

class AdministrarComentariosContacto(admin.ModelAdmin):
    list_display=('id', 'mensaje')
    search_fields=('id', 'created')
    date_hierarchy='created'
    readonly_fields=('created', 'id')

admin.site.register(ComentarioContacto, AdministrarComentariosContacto)


