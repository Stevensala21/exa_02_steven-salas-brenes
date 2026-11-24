from datetime import datetime
from pymongo import ASCENDING, DESCENDING
from subrutinas import get_db, formatear_fecha

db = get_db()



def consulta_filtro(provincia="Guanacaste"):
    filtro = {"ubicacion.provincia": {"$eq": provincia}}
    proy = {"_id": 1, "fecha_evento": 1, "duracion_seg": 1, "ubicacion.localidad": 1}
    cursor = db.avistamientos.find(filtro, proy).sort(
        [("duracion_seg", DESCENDING), ("fecha_evento", ASCENDING)]).limit(10)
    print("--- Avistamientos en", provincia, "---")
    for a in cursor:
        print(a["_id"], a["fecha_evento"], a.get("duracion_seg"), a["ubicacion"]["localidad"])



def consulta_fechas(inicio, fin):
    filtro = {"fecha_evento": {"$gte": inicio, "$lte": fin}}
    print("--- Reportes entre fechas ---")
    for a in db.avistamientos.find(filtro).sort("fecha_evento", ASCENDING).limit(20):
        print(a["_id"], formatear_fecha(a["fecha_evento"]))



def reporte_lookup():
    pipeline = [
        {"$lookup": {"from": "categorias_fenomeno", "localField": "id_categoria",
                     "foreignField": "_id", "as": "categoria"}},
        {"$lookup": {"from": "observadores", "localField": "id_observador",
                     "foreignField": "_id", "as": "observador"}},
        {"$unwind": "$categoria"},
        {"$unwind": "$observador"},
        {"$project": {"_id": 1, "duracion_seg": 1, "fenomeno": "$categoria.nombre",
                      "alias": "$observador.alias_o_estacion",
                      "localidad": "$ubicacion.localidad"}},
        {"$limit": 50},
    ]
    resultados = list(db.avistamientos.aggregate(pipeline))
    print("--- Reporte con lookup ---")
    for r in resultados:
        print(f"{r['_id']} | {r['fenomeno']} | {r['alias']} | {r['localidad']}")
    return resultados



def filtrar_largos(resultados):
    # algunos no tienen duracion_seg, por eso uso get
    largos = [r for r in resultados if r.get("duracion_seg", 0) > 200]
    print("--- Duracion mayor a 200 seg:", len(largos), "---")
    for r in largos:
        print(r["_id"], r["duracion_seg"])
    return largos


if __name__ == "__main__":
    consulta_filtro("Guanacaste")
    consulta_fechas(datetime(2024, 10, 1), datetime(2024, 10, 31, 23, 59))
    res = reporte_lookup()
    filtrar_largos(res)
