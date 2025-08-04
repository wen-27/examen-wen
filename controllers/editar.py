from .hamburgesas import ARCHIVO_HAMBURGESAS as archivo_hamburguesas
from .ingredientes import ARCHIVO_INGREDIENTES as archivo_ingredientes
from .categorias import ARCHIVO_CATEGORIAS as archivo_categorias
from .chef import ARCHIVO_CHEF as archivo_chef
from utils.helpers import leer_json
import json

def editar(termino, nuevo_dato, tipo):
    resultados = []
    try:
        hamburgesas = leer_json(archivo_hamburguesas)
        editado = False
        for hamburgesa in hamburgesas:
            if hamburgesa[tipo] == termino:
                hamburgesa[tipo] = nuevo_dato
                resultados.append(hamburgesa)
                editado = True
        if editado:
            with open(archivo_hamburguesas, "w") as f:
                json.dump(hamburgesas, f, indent=4)

        ingredientes = leer_json(archivo_ingredientes)
        editado = False
        for ingrediente in ingredientes:
            if ingrediente[tipo] == termino:
                ingrediente[tipo] = nuevo_dato
                resultados.append(ingrediente)
                editado = True
        if editado:
            with open(archivo_ingredientes, "w") as f:
                json.dump(ingredientes, f, indent=4)

        chefs = leer_json(archivo_chef)
        editado = False
        for chef in chefs:
            if chef [tipo] == termino:
                chef [tipo] = nuevo_dato
                resultados.append(chef)
                editado = True
        if editado:
            with open(archivo_chef, "w") as f:
                json.dump(chefs, f, indent=4)

        categorias = leer_json(archivo_categorias)
        editado = False
        for categoria in categorias:
            if categoria [tipo] == termino:
                categoria [tipo] = nuevo_dato
                resultados.append(categoria)
                editado = True
        if editado:
            with open(archivo_categorias, "w") as f:
                json.dump(categorias, f, indent=4)

    except Exception as e:
        print(f"\nError en la edición: {str(e)}")
    return resultados