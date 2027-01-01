"""
Módulo: logica_negocio.py
Autor: Jeancarlo Pérez Pérez
Fecha: 30/12/2026
Ejecución: python main.py
"""

import json
import os

# Ruta del archivo de juegos y constantes válidas
ARCHIVO_JUEGOS = "juegos.json"
ESTADOS_VALIDOS = ("Pendiente", "Jugando", "Completado")


def cargar_juegos():
    """
    Permite cargar los juegos que ya han sido guardados en
    'juegos.json', y si el archivo no existe devuelve una
    lista vacia [].
    """

    if not os.path.exists(ARCHIVO_JUEGOS):
        return []

    with open(ARCHIVO_JUEGOS, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_juegos(juegos):
    """
    Guarda el juego que el usuario haya registrado en el
    archivo 'juegos.json' automáticamente.
    """

    with open(ARCHIVO_JUEGOS, "w", encoding="utf-8") as archivo:
        json.dump(juegos, archivo, indent=4, ensure_ascii=False)


def agregar_juego(nombre, anio, multijugador, estado="Pendiente"):
    """
    La función registra un videojuego si los datos
    ingresados son válidos y no están duplicados.
    Si hay algún error retorna False.
    """

    nombre = nombre.strip()

    if not nombre:
        return False
    if type(anio) is not int or anio < 1970 or anio > 2030:
        return False
    if type(multijugador) is not bool:
        return False
    if estado not in ESTADOS_VALIDOS:
        return False

    juegos = cargar_juegos()

    for juego in juegos:
        if nombre.lower() == juego["nombre"].lower():
            return False

    nuevo_id = max((juego["id"] for juego in juegos), default=0) + 1

    nuevo_juego = {
        "id": nuevo_id,
        "nombre": nombre,
        "anio": anio,
        "multijugador": multijugador,
        "estado": estado,
    }

    juegos.append(nuevo_juego)
    guardar_juegos(juegos)
    return True


def actualizar_estado(id_juego, nuevo_estado):
    """
    Permite que el usuario pueda actualizar su
    estado de un videojuego utilizando su ID.
    """

    if type(id_juego) is not int:
        return False
    if nuevo_estado not in ESTADOS_VALIDOS:
        return False

    juegos = cargar_juegos()

    for juego in juegos:
        if id_juego == juego["id"]:
            juego["estado"] = nuevo_estado
            guardar_juegos(juegos)
            return True
    return False


def eliminar_juego(id_juego):
    """
    Elimina juegos de la lista, funciona mediante
    el ID del mismo.
    """

    if type(id_juego) is not int:
        return False

    juegos = cargar_juegos()
    juegos_filtrados = [juego for juego in juegos if juego["id"] != id_juego]

    if len(juegos_filtrados) == len(juegos):
        return False

    guardar_juegos(juegos_filtrados)
    return True
