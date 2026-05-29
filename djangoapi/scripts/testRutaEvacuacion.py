from scripts.rutaEvacuacion import RutasEvacuacion


def run(*args):

    r = RutasEvacuacion()

    d_insert = {

        'nombre': 'Ruta Test',

        'tipo': 'carretera',

        'estado': 'operativa',

        'coords': (

            (-0.39, 39.46),
            (-0.38, 39.47),
            (-0.37, 39.48)

        )

    }

    result_insert = r.insert(d_insert)

    print(result_insert)

    new_id = result_insert['data'][0]['id']

    print(

        r.selectAsDicts({

            'id': new_id

        })

    )

    print(

        r.delete({

            'id': new_id

        })

    )