from .chef import ARCHIVO_CHEF as archivo_chef
from .hamburgesas import ARCHIVO_HAMBURGESAS as archivo_hamburguesas
from .ingredientes import ARCHIVO_INGREDIENTES as archivo_ingredientes
from .categorias import ARCHIVO_CATEGORIAS as archivo_categorias
from utils.helpers import leer_json


def buscar(termino, tipo):
    bander = True
    try:
        # Libros
        hamburgesas = leer_json(archivo_hamburguesas)
        for hamburgesa in hamburgesas:
            if hamburgesa[tipo] == termino:
                bander = False
                print("="*20, "hamburgesa encontrada", "="*20)
                print(f"{'ID':<5} {'nombre':<15} {'descripcion':<15} {'ingredientes':<15} {'precio':<10} {'chef':<10}")
                print("-" * 95)

                print(f"{hamburgesa['id']:<5} {hamburgesa['nombre']:<15} {hamburgesa['descripcion']:<15} "
                        f"{hamburgesa['ingredientes']:<15} {hamburgesa['precio']:<15} {hamburgesa['chef']:<15} ")

        # Música
        ingredientes = leer_json(archivo_ingredientes)
        for ingrediente in ingredientes:
            if ingrediente [tipo] == termino:
                bander = False
                print("="*20, "ingrediente encontrado", "="*20)
                
                print(f"{'ID':<6} {'nombre':<20} {'descripcion':<20} {'valor':<12} {'stock':<10} ")
                print("-" * 130)


                print(f"{ingrediente['id']:<6} {ingrediente['nombre']:<20} {ingrediente['descripcion']:<20} {ingrediente['valor']:<12} "
                    f"{ingrediente['stock']:<10} ")
                

        # Películas
        chefs = leer_json(archivo_chef)
        for chef in chefs:
            if chef [tipo] == termino:
                bander = False
                print("="*20, "chef encontrado", "="*20)
                print(f"{'ID':<6} {'nombre':<20} {'especialidad':<20}")
                print("-" * 100)
                
                print(f"{chef['id']:<6} {chef['nombre']:<20} {chef['especialidad']:<20} ")


        categorias = leer_json(archivo_categorias)
        for categoria in categorias:
            if categoria [tipo] == termino:
                bander = False
                print("="*20, "categoria encontrada", "="*20)
                print(f"{'ID':<6} {'nombre':<20} {'descripcion':<20}")
                print("-" * 100)
                
                print(f"{categoria['id']:<6} {categoria['nombre']:<20} {categoria['descripcion']:<20} ")

        if bander:
            print("No se encontraron resultados.")
    except Exception as e:
        print(f"\nError en la edición: {str(e)}")