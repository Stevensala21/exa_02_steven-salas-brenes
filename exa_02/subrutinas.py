from pymongo import MongoClient

CANTONES_COSTEROS = {"Puntarenas", "Esparza", "Montes de Oro", "Osa", "Quepos", "Golfito", "Parrita",
    "Corredores", "Garabito", "Liberia", "Nicoya", "Santa Cruz", "Bagaces", "Carrillo", "Cañas",
    "Abangares", "Nandayure", "La Cruz", "Hojancha", "Limón", "Pococí", "Siquirres", "Talamanca",
    "Matina", "Guácimo"}

CANTONES_MONTANOSOS = {"Tarrazú", "Aserrí", "Mora", "Acosta", "Turrubares", "Dota", "Pérez Zeledón",
    "León Cortés", "Puriscal", "San Ramón", "Zarcero", "Poás", "Valverde Vega", "Paraíso", "Jiménez",
    "Turrialba", "Alvarado", "Oreamuno", "El Guarco", "Barva", "Santa Bárbara", "San Rafael",
    "San Isidro", "Tilarán", "Buenos Aires", "Coto Brus"}

POBLADOS_INSULARES = {"Isla del Coco", "Isla Chira", "Isla Venado", "Isla Caballo", "Isla San Lucas",
    "Isla Tortuga", "Isla Cedros", "Isla Jesucita", "Isla Berrugate"}

MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto",
         "Septiembre", "Octubre", "Noviembre", "Diciembre"]


def get_db():
    cliente = MongoClient("mongodb://localhost:27017")
    return cliente["rcofa"]


def clasificar_tipo_zona(provincia: str, canton: str, poblado: str) -> str:
    # primero insular, luego costera, luego montañosa, si no es ninguna es urbana
    if poblado in POBLADOS_INSULARES:
        return "Insular"
    if canton in CANTONES_COSTEROS:
        return "Costera"
    if canton in CANTONES_MONTANOSOS:
        return "Montañosa"
    return "Urbana"


def formatear_fecha(fecha):
    # ej: 10 de Octubre de 2025, 14:30
    return f"{fecha.day} de {MESES[fecha.month - 1]} de {fecha.year}, {fecha.strftime('%H:%M')}"
