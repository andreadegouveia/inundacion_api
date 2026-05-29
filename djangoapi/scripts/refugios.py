from inundaciones.models import Refugio
from django.forms.models import model_to_dict
from django.contrib.gis.geos import Point


class Refugios:

    def insert(self, d):

        try:

            geom = Point(
                d['lon'],
                d['lat'],
                srid=25830
            )

            exists = Refugio.objects.filter(

                nombre=d['nombre']

            )

            if exists.exists():

                return {

                    'ok': False,

                    'message': 'Refugio already exists',

                    'data': []

                }


            r = Refugio(
                nombre=d['nombre'],
                tipo=d['tipo'],
                capacidad=d['capacidad'],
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

            l = list(Refugio.objects.filter(id=id))

            if len(l) == 0:

                return {
                    'ok': False,
                    'message': f'Refugio id {id} does not exist',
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


    def update(self, d):

        try:

            id = d['id']

            l = list(Refugio.objects.filter(id=id))

            if len(l) == 0:

                return {
                    'ok': False,
                    'message': f'Refugio id {id} does not exist',
                    'data': []
                }

            r = l[0]

            r.nombre = d['nombre']
            r.tipo = d['tipo']
            r.capacidad = d['capacidad']

            r.geom = Point(
                d['lon'],
                d['lat'],
                srid=25830
            )

            r.save()

            return {
                'ok': True,
                'message': 'Data updated',
                'data': [
                    {
                        'rows_updated': 1
                    }
                ]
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

            deleted, _ = Refugio.objects.filter(id=id).delete()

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