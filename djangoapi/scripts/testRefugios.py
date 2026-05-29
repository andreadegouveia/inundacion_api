from scripts.refugios import Refugios


def run(*args):

    r = Refugios()

    d_insert = {
        'nombre': 'Refugio Script',
        'tipo': 'refugio',
        'capacidad': 350,
        'lon': -0.38,
        'lat': 39.47
    }

    result_insert = r.insert(d_insert)

    print(result_insert)

    new_id = result_insert['data'][0]['id']


    d_select = {
        'id': new_id
    }

    print(r.selectAsDicts(d_select))


    d_update = {
        'id': new_id,
        'nombre': 'Refugio Actualizado',
        'tipo': 'refugio',
        'capacidad': 500,
        'lon': -0.381,
        'lat': 39.471
    }

    print(r.update(d_update))


    print(r.delete({'id': new_id}))