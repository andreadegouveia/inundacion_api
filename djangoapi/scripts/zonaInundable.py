from inundaciones.models import ZonaInundable
from django.forms.models import model_to_dict
from django.contrib.gis.geos import Polygon


class ZonasInundables:


    def insert(self, d):

        try:

            geom = Polygon((
                d['coords']
            ), srid=25830)

            intersects = ZonaInundable.objects.filter(

            geom__intersects=geom

            )

            if intersects.exists():

                return {

                    'ok': False,

                    'message': 'Polygon intersects another polygon',

                    'data': []

                }
            
            exists = ZonaInundable.objects.filter(

                nombre=d['nombre']

            )

            if exists.exists():

                return {

                    'ok': False,

                    'message': 'Zona already exists',

                    'data': []

                }

            z = ZonaInundable(
                nombre=d['nombre'],
                nivel_riesgo=d['nivel_riesgo'],
                periodo_retorno=d['periodo_retorno'],
                geom=geom
            )

            z.save()

            return {
                'ok': True,
                'message': 'Data inserted',
                'data': [
                    {
                        'id': z.id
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

            l = list(ZonaInundable.objects.filter(id=id))

            if len(l) == 0:

                return {
                    'ok': False,
                    'message': f'Zona id {id} does not exist',
                    'data': []
                }

            z = l[0]

            di = model_to_dict(z)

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

            deleted, _ = ZonaInundable.objects.filter(id=id).delete()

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