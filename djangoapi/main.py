from myLib.connect import get_connection


conn = get_connection()

cursor = conn.cursor()

cursor.execute("""
    SELECT
        nombre,
        ST_IsValid(geom)
    FROM inundaciones.zonas_inundables;
""")

resultados = cursor.fetchall()

for fila in resultados:
    print(fila)

cursor.close()
conn.close()