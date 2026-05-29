from inundaciones.models import RutaEvacuacion
from django.forms.models import model_to_dict
from django.contrib.gis.geos import LineString


class RutasEvacuacion:


    def insert(self, d):

        try:

            geom = LineString(
                d['coords'],
                srid=25830
            )

            exists = RutaEvacuacion.objects.filter(

                nombre=d['nombre']

            )

            if exists.exists():

                return {

                    'ok': False,

                    'message': 'Ruta already exists',

                    'data': []

                }

            r = RutaEvacuacion(
                nombre=d['nombre'],
                tipo=d['tipo'],
                estado=d['estado'],
                geom=geom
            )

            r.save()

            return {
                'ok': True,
                'message': 'Data inserted',
                'data': [
                    {
                        'id': r.id
                    }
                ]
            }

        except Exception as e:

            return {
                'ok': False,
                'message': str(e),
                'data': None
            }


    def selectAsDicts(self, d):

        try:

            id = d['id']

            l = list(RutaEvacuacion.objects.filter(id=id))

            if len(l) == 0:

                return {
                    'ok': False,
                    'message': f'Ruta id {id} does not exist',
                    'data': []
                }

            r = l[0]

            di = model_to_dict(r)

            return {
                'ok': True,
                'message': 'Data retrieved',
                'data': [di]
            }

        except Exception as e:

            return {
                'ok': False,
                'message': str(e),
                'data': None
            }


    def delete(self, d):

        try:

            id = d['id']

            deleted, _ = RutaEvacuacion.objects.filter(id=id).delete()

            return {
                'ok': True,
                'message': 'Data deleted',
                'data': [
                    {
                        'rows_deleted': deleted
                    }
                ]
            }

        except Exception as e:

            return {
                'ok': False,
                'message': str(e),
                'data': None
            }