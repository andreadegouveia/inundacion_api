from django.contrib.gis.geos import GEOSGeometry 
from django.forms.models import model_to_dict
from django.db import connection

# Evitamos el conflicto de nombres usando un alias para el modelo de Django
from inundaciones.models import RutaEvacuacion as RutaEvacuacionModel
from djangoapi.settings import EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION

class RutaEvacuacion:

    def insert(self, d: dict):
        cur = connection.cursor()
        cur.execute("select st_snaptogrid(st_geomfromtext(%s, %s), %s)", [d['geom'], EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION])
        snapped_wkb = cur.fetchall()[0][0]

        g = GEOSGeometry(snapped_wkb, srid=EPSG_FOR_GEOMETRIES)
        if not g.valid:
            return {'ok': False, 'message': 'Geometría inválida', 'data': []}
        
        d['geom'] = g

        # Usamos el modelo aliasado para guardar
        b = RutaEvacuacionModel(**d)
        b.save()
        
        res = model_to_dict(b)
        res['geom'] = g.wkt
        return {'ok': True, 'message': 'Ruta de evacuación insertada', 'data': [res]}

    def update(self, d: dict):
        cur = connection.cursor()
        cur.execute("select st_snaptogrid(st_geomfromtext(%s, %s), %s)", [d['geom'], EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION])
        snapped_wkb = cur.fetchall()[0][0]

        g = GEOSGeometry(snapped_wkb, srid=EPSG_FOR_GEOMETRIES)
        if not g.valid:
            return {'ok': False, 'message': 'Geometría inválida', 'data': []}
        
        l = list(RutaEvacuacionModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': f"No existe ruta con id {d['id']}", 'data': []}
        
        b = l[0]
        b.geom = g
        b.nombre = d.get('nombre', b.nombre)
        b.tipo = d.get('tipo', b.tipo)
        b.estado = d.get('estado', b.estado)
        b.save()
        
        return {'ok': True, 'message': 'Ruta actualizada', 'data': [{'rows_updated': 1}]}

    def delete(self, d: dict):
        l = list(RutaEvacuacionModel.objects.filter(id=d['id']))
        if not l:
            return {"ok": False, "message": f"No existe ruta con id {d['id']}", "data": []}
            
        b = l[0]
        b.delete()
        return {'ok': True, 'message': 'Ruta borrada', 'data': [{'rows_deleted': 1}]}

    def selectAsDicts(self, d: dict):
        l = list(RutaEvacuacionModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': 'No encontrado', 'data': []}
            
        b = l[0]
        res = model_to_dict(b)
        res['geom'] = GEOSGeometry(res['geom']).wkt
        return {'ok': True, 'message': 'Recuperado', 'data': [res]}

    def selectAsTuples(self, d: dict):
        l = list(RutaEvacuacionModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': 'No encontrado', 'data': []}
            
        b = l[0]
        tup = (b.id, b.nombre, b.tipo, b.estado, b.geom.wkt)
        return {'ok': True, 'message': 'Recuperado como tupla', 'data': [tup]}
    
    def selectAll(self):
        l = list(RutaEvacuacionModel.objects.all())
        res = []
        for b in l:
            d = model_to_dict(b)
            d['geom'] = GEOSGeometry(d['geom']).wkt
            res.append(d)
        if not res:
            return {'ok': False, 'message': 'No hay rutas registradas', 'data': []}
        return {'ok': True, 'message': 'Recuperadas todas', 'data': res}