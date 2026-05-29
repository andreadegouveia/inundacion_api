from scripts.zonaInundable import ZonasInundables


def run(*args):

    z = ZonasInundables()

    d_insert = {

        'nombre': 'Zona Test',

        'nivel_riesgo': 'alto',

        'periodo_retorno': 50,

        'coords': (

            (-0.39, 39.46),
            (-0.36, 39.46),
            (-0.36, 39.48),
            (-0.39, 39.48),
            (-0.39, 39.46)

        )

    }

    result_insert = z.insert(d_insert)

    print(result_insert)

    result_insert2 = z.insert({

    'nombre': 'Zona Superpuesta',

    'nivel_riesgo': 'alto',

    'periodo_retorno': 100,

    'coords': (

        (-0.38, 39.47),
        (-0.35, 39.47),
        (-0.35, 39.49),
        (-0.38, 39.49),
        (-0.38, 39.47)

    )

    })

    print(result_insert2)


    new_id = result_insert['data'][0]['id']

    print(

        z.selectAsDicts({

            'id': new_id

        })

    )

    print(

        z.delete({

            'id': new_id

        })

    )
