import psycopg

conn = psycopg.connect(
    dbname="desweb",
    user="postgres",
    password="postgres",
    host="postgis",
    port="5432"
)

cur = conn.cursor()

cur.execute("""
    SELECT
        nombre,
        ST_AsGeoJSON(geom)
    FROM prueba.lugares;
""")

resultados = cur.fetchall()

print(resultados)

cur.close()
conn.close()