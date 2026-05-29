from django.contrib.gis.geos import GEOSGeometry 
from django.forms.models import model_to_dict
from django.db import connection

# Evitamos el conflicto de nombres usando un alias para el modelo de Django
from inundaciones.models import Refugio as RefugioModel
from djangoapi.settings import EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION

class Refugios:

    def insert(self, d: dict):
        # Validación de seguridad: si no viene geometría, cancelamos antes de que rompa la BD
        if not d.get('geom'):
            return {'ok': False, 'message': 'Falta la geometría del refugio. Selecciona un punto en el mapa.', 'data': []}

        cur = connection.cursor()
        cur.execute("select st_snaptogrid(st_geomfromtext(%s, %s), %s)", [d['geom'], EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION])
        snapped_wkb = cur.fetchall()[0][0]

        g = GEOSGeometry(snapped_wkb, srid=EPSG_FOR_GEOMETRIES)
        if not g.valid:
            return {'ok': False, 'message': 'Geometría inválida', 'data': []}
        
        d['geom'] = g
        
        # Usamos el modelo aliasado para guardar
        b = RefugioModel(**d)
        b.save()
        
        res = model_to_dict(b)
        res['geom'] = g.wkt
        return {'ok': True, 'message': 'Refugio insertado correctamente', 'data': [res]}

    def update(self, d: dict):
        if not d.get('id'):
            return {'ok': False, 'message': 'Falta el ID para actualizar', 'data': []}

        l = list(RefugioModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': f"No existe refugio con id {d['id']}", 'data': []}
        
        b = l[0]

        # Solo recalculamos la geometría si realmente se envía una nueva desde el mapa
        if d.get('geom'):
            cur = connection.cursor()
            cur.execute("select st_snaptogrid(st_geomfromtext(%s, %s), %s)", [d['geom'], EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION])
            snapped_wkb = cur.fetchall()[0][0]
            g = GEOSGeometry(snapped_wkb, srid=EPSG_FOR_GEOMETRIES)
            if g.valid:
                b.geom = g

        # Actualizamos el resto de campos usando .get() seguro
        b.nombre = d.get('nombre', b.nombre)
        b.tipo = d.get('tipo', b.tipo)
        b.capacidad = d.get('capacidad', b.capacidad)
        b.save()
        
        return {'ok': True, 'message': 'Refugio actualizado', 'data': [{'rows_updated': 1}]}

    def delete(self, d: dict):
        l = list(RefugioModel.objects.filter(id=d['id']))
        if not l:
            return {"ok": False, "message": f"No existe refugio con id {d['id']}", "data": []}
            
        b = l[0]
        b.delete()
        return {'ok': True, 'message': 'Refugio borrado', 'data': [{'rows_deleted': 1}]}

    def selectAsDicts(self, d: dict):
        l = list(RefugioModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': 'No encontrado', 'data': []}
            
        b = l[0]
        res = model_to_dict(b)
        res['geom'] = GEOSGeometry(res['geom']).wkt
        return {'ok': True, 'message': 'Recuperado', 'data': [res]}

    def selectAsTuples(self, d: dict):
        l = list(RefugioModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': 'No encontrado', 'data': []}
            
        b = l[0]
        tup = (b.id, b.nombre, b.tipo, b.capacidad, b.geom.wkt)
        return {'ok': True, 'message': 'Recuperado como tupla', 'data': [tup]}

    def selectAll(self):
        l = list(RefugioModel.objects.all())
        res = []
        for b in l:
            d = model_to_dict(b)
            d['geom'] = GEOSGeometry(d['geom']).wkt
            res.append(d)
        if not res:
            return {'ok': False, 'message': 'No hay refugios registrados', 'data': []}
        return {'ok': True, 'message': 'Recuperados todos', 'data': res}