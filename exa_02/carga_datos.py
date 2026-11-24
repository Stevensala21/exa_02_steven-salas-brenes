import csv
import random
from datetime import datetime, timedelta
from subrutinas import get_db, clasificar_tipo_zona

db = get_db()



def cargar_ubicaciones(ruta="ubicaciones.csv"):

    db.ubicaciones.drop()
    docs = []
    with open(ruta, encoding="utf-8-sig") as f:
        for fila in csv.DictReader(f, delimiter=";"):
            doc = {
                "id_sector": fila["Id"],
                "provincia": fila["Provincia"],
                "canton": fila["Cantón"],
                "distrito": fila["Distrito"],
                "poblado": fila["Poblado"],
            }
            doc["tipo_zona"] = clasificar_tipo_zona(doc["provincia"], doc["canton"], doc["poblado"])
            docs.append(doc)
    db.ubicaciones.insert_many(docs)
    print("ubicaciones cargadas:", len(docs))


def cargar_categorias():
    db.categorias_fenomeno.drop()
    cats = [
        (1, "Luminaria estacionaria", "Luz fija en el cielo"),
        (2, "Eco radar no identificado", "Señal en radar sin explicación"),
        (3, "Estela luminosa", "Rastro de luz en movimiento"),
        (4, "Objeto Volador NO Identificado", "Objeto que no se pudo identificar"),
    ]
    for c in cats:
        db.categorias_fenomeno.insert_one({"_id": c[0], "nombre": c[1], "descripcion": c[2]})


def cargar_observadores():
    db.observadores.drop()
    obs = [
        {"_id": 1, "alias_o_estacion": "Pedro", "rol": "Testigo ciudadano", "indice_confiabilidad": 0.6},
        {"_id": 2, "alias_o_estacion": "Radar Caldera", "rol": "Operador radar", "indice_confiabilidad": 0.9},
        {"_id": 3, "alias_o_estacion": "Estacion Turrialba", "rol": "Estación meteorológica", "indice_confiabilidad": 0.85},
        {"_id": 4, "alias_o_estacion": "Maria", "rol": "Testigo ciudadano", "indice_confiabilidad": 0.5},
        {"_id": 5, "alias_o_estacion": "Radar Limon", "rol": "Operador radar", "indice_confiabilidad": 0.95},
    ]
    db.observadores.insert_many(obs)



def insertar_categoria(id_, nombre, descripcion):
    db.categorias_fenomeno.insert_one({"_id": id_, "nombre": nombre, "descripcion": descripcion})

def modificar_categoria(id_, nuevos_datos):
    r = db.categorias_fenomeno.update_one({"_id": id_}, {"$set": nuevos_datos})
    return r.modified_count

def borrar_categoria(id_):
    return db.categorias_fenomeno.delete_one({"_id": id_}).deleted_count


def insertar_observador(id_, alias, rol, confiabilidad):
    db.observadores.insert_one({"_id": id_, "alias_o_estacion": alias, "rol": rol,
                                "indice_confiabilidad": confiabilidad})

def modificar_observador(id_, nuevos_datos):
    r = db.observadores.update_one({"_id": id_}, {"$set": nuevos_datos})
    return r.modified_count

def borrar_observador(id_):
    return db.observadores.delete_one({"_id": id_}).deleted_count



def generar_avistamientos(cantidad=10000):
    db.avistamientos.drop()
    ubicaciones = list(db.ubicaciones.find())
    ids_cat = [c["_id"] for c in db.categorias_fenomeno.find()]
    ids_obs = [o["_id"] for o in db.observadores.find()]

    docs = []
    for i in range(1, cantidad + 1):
        u = random.choice(ubicaciones)
        fecha = datetime(2024, 1, 1) + timedelta(seconds=random.randint(0, 2 * 365 * 24 * 3600))
        doc = {
            "_id": "REP-" + str(i).zfill(8),
            "fecha_evento": datetime.strptime(fecha.strftime("%Y-%m-%d %H:%M:%S"), "%Y-%m-%d %H:%M:%S"),
            "id_categoria": random.choice(ids_cat),
            "id_observador": random.choice(ids_obs),
            "ubicacion": {
                "id_sector": u["id_sector"],
                "provincia": u["provincia"],
                "canton": u["canton"],
                "distrito": u["distrito"],
                "localidad": u["poblado"],
            },
        }

        if random.random() < 0.9:
            doc["duracion_seg"] = random.randint(5, 600)
        if random.random() < 0.7:
            doc["telemetria_entorno"] = {
                "visibilidad_km": round(random.uniform(0.5, 30), 1),
                "nubosidad_pct": random.randint(0, 100),
                "viento_nudos": round(random.uniform(0, 40), 1),
            }
        if random.random() < 0.2:
            doc["comentario"] = "Reporte con testigos adicionales"
        docs.append(doc)

    db.avistamientos.insert_many(docs)
    print("avistamientos generados:", len(docs))


if __name__ == "__main__":
    cargar_ubicaciones()
    cargar_categorias()
    cargar_observadores()
    generar_avistamientos(10000)
