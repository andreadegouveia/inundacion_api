import json
from django.http import JsonResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

# Cambiamos el nombre aquí usando un alias único (Controller)
from .inundaciones_django.refugio_django import Refugios as RefugiosController
from .inundaciones_django.zonainundable_django import ZonaInundable as ZonaInundableController
from .inundaciones_django.rutaevaluacion_django import RutaEvacuacion as RutaEvacuacionController

# ==========================================
# 1. ZONA INUNDABLE
# ==========================================
@method_decorator(csrf_exempt, name='dispatch')
class ZonaInundable(View):
    def get(self, request, action, id=None):
        controlador = ZonaInundableController() # <- Usar el alias corregido
        if action == 'selectall':
            return JsonResponse(controlador.selectAll())
        elif action == 'selectone' and id is not None:
            return JsonResponse(controlador.selectAsDicts({'id': id}))
        return JsonResponse({'ok': False, 'message': 'Acción GET no válida'})

    def post(self, request, action, id=None):
        controlador = ZonaInundableController() # <- Usar el alias corregido
        
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            data = request.POST.dict()

        if id is not None:
            data['id'] = id
            
        if action == 'insert':
            return JsonResponse(controlador.insert(data))
        elif action == 'update':
            return JsonResponse(controlador.update(data))
        elif action == 'delete':
            return JsonResponse(controlador.delete(data))
        
        return JsonResponse({'ok': False, 'message': 'Acción POST no válida'})


# ==========================================
# 2. REFUGIOS
# ==========================================
@method_decorator(csrf_exempt, name='dispatch')
class Refugios(View):
    def get(self, request, action, id=None):
        controlador = RefugiosController() # <- Usar el alias corregido
        # ... resto de tu código igual ...
        if action == 'selectall':
            return JsonResponse(controlador.selectAll())
        elif action == 'selectone' and id is not None:
            return JsonResponse(controlador.selectAsDicts({'id': id}))
        return JsonResponse({'ok': False, 'message': 'Acción GET no válida'})

    def post(self, request, action, id=None):
        controlador = RefugiosController() # <- Usar el alias corregido
        # ... resto de tu código igual ...
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            data = request.POST.dict()
        if id is not None: data['id'] = id
        if action == 'insert': return JsonResponse(controlador.insert(data))
        elif action == 'update': return JsonResponse(controlador.update(data))
        elif action == 'delete': return JsonResponse(controlador.delete(data))
        return JsonResponse({'ok': False, 'message': 'Acción POST no válida'})


# ==========================================
# 3. RUTAS DE EVACUACIÓN
# ==========================================
@method_decorator(csrf_exempt, name='dispatch')
class RutaEvacuacion(View):
    def get(self, request, action, id=None):
        controlador = RutaEvacuacionController() # <- Usar el alias corregido
        # ... resto de tu código igual ...
        if action == 'selectall':
            return JsonResponse(controlador.selectAll())
        elif action == 'selectone' and id is not None:
            return JsonResponse(controlador.selectAsDicts({'id': id}))
        return JsonResponse({'ok': False, 'message': 'Acción GET no válida'})

    def post(self, request, action, id=None):
        controlador = RutaEvacuacionController() # <- Usar el alias corregido
        # ... resto de tu código igual ...
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            data = request.POST.dict()
        if id is not None: data['id'] = id
        if action == 'insert': return JsonResponse(controlador.insert(data))
        elif action == 'update': return JsonResponse(controlador.update(data))
        elif action == 'delete': return JsonResponse(controlador.delete(data))
        return JsonResponse({'ok': False, 'message': 'Acción POST no válida'})