from django.contrib.gis.geos import GEOSGeometry 
from django.forms.models import model_to_dict
from django.db import connection

# Evitamos el conflicto de nombres usando un alias para el modelo de Django
from inundaciones.models import ZonaInundable as ZonaInundableModel
from djangoapi.settings import EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION

class ZonaInundable:

    def insert(self, d: dict):
        cur = connection.cursor()
        query = "select st_snaptogrid(st_geomfromtext(%s, %s), %s)"
        cur.execute(query, [d['geom'], EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION])
        snapped_wkb = cur.fetchall()[0][0]

        g = GEOSGeometry(snapped_wkb, srid=EPSG_FOR_GEOMETRIES)
        if not g.valid:
            return {'ok': False, 'message': 'Geometría inválida', 'data': []}
        
        # Corrección: Nombre real de la tabla en la base de datos
        query_intersect = "select id from inundaciones_zonainundable where ST_relate(geom, %s, 'T********')"
        cur.execute(query_intersect, [snapped_wkb])
        r = cur.fetchall()
        if len(r) > 0:
             return {'ok': False, 'message': 'La zona se superpone con otra existente', 'data': r}

        d['geom'] = g

        # Usamos el modelo aliasado para guardar
        b = ZonaInundableModel(**d)
        b.save()
        
        res = model_to_dict(b)
        res['geom'] = g.wkt
        return {'ok': True, 'message': 'Zona inundable insertada', 'data': [res]}

    def update(self, d: dict):
        cur = connection.cursor()
        cur.execute("select st_snaptogrid(st_geomfromtext(%s, %s), %s)", [d['geom'], EPSG_FOR_GEOMETRIES, ST_SNAP_PRECISION])
        snapped_wkb = cur.fetchall()[0][0]

        g = GEOSGeometry(snapped_wkb, srid=EPSG_FOR_GEOMETRIES)
        if not g.valid:
            return {'ok': False, 'message': 'Geometría inválida', 'data': []}
        
        l = list(ZonaInundableModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': f"No existe zona con id {d['id']}", 'data': []}
        
        b = l[0]
        b.geom = g
        b.nombre = d.get('nombre', b.nombre)
        b.nivel_riesgo = d.get('nivel_riesgo', b.nivel_riesgo)
        b.periodo_retorno = d.get('periodo_retorno', b.periodo_retorno)
        b.save()
        
        return {'ok': True, 'message': 'Zona inundable actualizada', 'data': [{'rows_updated': 1}]}

    def delete(self, d: dict):
        l = list(ZonaInundableModel.objects.filter(id=d['id']))
        if not l:
            return {"ok": False, "message": f"No existe zona con id {d['id']}", "data": []}
            
        b = l[0]
        b.delete()
        return {'ok': True, 'message': 'Zona inundable borrada', 'data': [{'rows_deleted': 1}]}

    def selectAsDicts(self, d: dict):
        l = list(ZonaInundableModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': 'No encontrado', 'data': []}
            
        b = l[0]
        res = model_to_dict(b)
        res['geom'] = GEOSGeometry(res['geom']).wkt
        return {'ok': True, 'message': 'Recuperado', 'data': [res]}

    def selectAsTuples(self, d: dict):
        l = list(ZonaInundableModel.objects.filter(id=d['id']))
        if not l:
            return {'ok': False, 'message': 'No encontrado', 'data': []}
            
        b = l[0]
        tup = (b.id, b.nombre, b.nivel_riesgo, b.periodo_retorno, b.geom.wkt)
        return {'ok': True, 'message': 'Recuperado como tupla', 'data': [tup]}

    def selectAll(self):
        l = list(ZonaInundableModel.objects.all())
        res = []
        for b in l:
            d = model_to_dict(b)
            d['geom'] = GEOSGeometry(d['geom']).wkt
            res.append(d)
        if not res:
            return {'ok': False, 'message': 'No hay zonas inundables registradas', 'data': []}
        return {'ok': True, 'message': 'Recuperados todos', 'data': res}