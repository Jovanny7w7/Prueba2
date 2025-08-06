from django.shortcuts import render
from .models import Alumnos   #Accedemos la modelo alumno que contiene la estructura de la tabla
from .froms import ComentarioContactoForm
from .models import ComentarioContacto  
from django.shortcuts import get_object_or_404
import datetime


def registros (request):
    alumnos=Alumnos.objects.all() #all recupera todos los objetos del modelo(registros de la tabla alumnos)

    return render(request, "registros/principal.html",{'alumnos':alumnos})
    #Indicamos el lugar donde se renderiza el resultado de esta vista y enviamos la lista de alumnos recuperados
 
def registrar(request):
    if request.method=='POST':
        form=ComentarioContactoForm(request.POST)
        if form.is_valid():
            form.save()
            comentarios = ComentarioContacto.objects.all()
            return render(request, "registros/comentario.html", 
                          {'comentarios': comentarios})
        form=ComentarioContactoForm()
        return render(request,'registros/contacto.html',{form:form})
def contacto(request):
    return render(request, "registros/contacto.html")

from .models import ComentarioContacto

def comentario(request):
    comentarios = ComentarioContacto.objects.all()
    return render(request, "registros/comentario.html", {'comentarios': comentarios})

def eliminarComentarioContacto(request, id,
        confirmacion='registros/confirmarEliminacion.html'):
        comentario = get_object_or_404(ComentarioContacto, id=id)
        if request.method=='POST': 
             comentario.delete()
             comentarios=ComentarioContacto.objects.all()
             return render(request,"registros/Contacto.html",
                           {'comentarios':comentarios})
        return render(request, confirmacion, {'object':comentario})



def consultarComentarioIndividual(request, id):
    comentario = ComentarioContacto.objects.get(id=id)  
    return render(request,"registros/formEditarComentario.html",
                  {'comentario':comentario})

def editarComentarioContacto(request, id):
    comentario = get_object_or_404(ComentarioContacto, id=id)
    form = ComentarioContactoForm(request.POST, instance=comentario)
    if form.is_valid():
         form.save()
         comentarios = ComentarioContacto.objects.all()
         return  render(request,"registros/Contacto.html",
                       {'comentarios':comentario} )
    return render (request,"registros/formEditarComentario.html",
                   {'comentario':comentario})


def consultar1(request):
    alumnos=Alumnos.objects.filter(carrera="TI")
    return render(request,"registros/consultas.html",{'alumnos':alumnos})


def consultar2(request):
    alumnos=Alumnos.objects.filter(carrera="TIC").filter(turno="Matutino")
    return render(request,"registros/consultas.html",{'alumnos':alumnos})


def consultar3(request):
    alumnos=Alumnos.objects.only("matricula","nombre","carrera","turno","imagen")
    return render(request,"registros/consultas.html",{'alumnos':alumnos})


def consultar4(request):
    alumnos=Alumnos.objects.filter(turno__contains="Vesp")
    return render(request,"registros/consultas.html",{'alumnos':alumnos})


def consultar5(request):
    alumnos=Alumnos.objects.filter(nombre__in=["Juan","monse"])
    return render(request,"registros/consultas.html",{'alumnos':alumnos})




def consultar6(request):
    fechaInicio=datetime.date(2025,6,23)
    fechaFin=datetime.date(2025,7,10)
    alumnos=Alumnos.objects.filter(created__range=(fechaInicio,fechaFin))
    return render(request,"registros/consultas.html",{'alumnos':alumnos})


def consultar7(request):
    alumnos=Alumnos.objects.filter(comentario__coment__contains='No inscrito')
    return render(request,"registros/consultas.html",{'alumnos':alumnos})






def consultarcomentariocontacto1(request):
    fechaInicio = datetime.date(2025, 7, 8)
    fechaFin = datetime.date(2025, 7, 10)
    comentarios = ComentarioContacto.objects.filter(created__range=(fechaInicio, fechaFin))
    return render(request, "registros/comentario.html", {'comentarios': comentarios})


def consuconsultarcomentariocontacto2(request):
    comentarios = ComentarioContacto.objects.filter(mensaje__contains='Ola')
    return render(request, "registros/comentario.html", {'comentarios': comentarios})


def consuconsultarcomentariocontacto3(request):
     comentarios = ComentarioContacto.objects.filter(usuario__in=["monse"])
     return render(request, "registros/comentario.html", {'comentarios': comentarios})


def consuconsultarcomentariocontacto4(request):
     comentarios = ComentarioContacto.objects.only("mensaje")
     return render(request, "registros/comentario.html", {'comentarios': comentarios})


def consuconsultarcomentariocontacto5(request):
    comentarios = ComentarioContacto.objects.filter(usuario__in=["monse"],mensaje__icontains="Comentario2")
    return render(request, "registros/comentario.html", {'comentarios': comentarios})








