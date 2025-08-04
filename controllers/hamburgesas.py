from utils.screenControllers import *
from utils.helpers import *

ARCHIVO_HAMBURGESAS= "./data/hamburgesas.json"

def cargar_hamburgesas():
    if not os.path.exists(ARCHIVO_HAMBURGESAS):
        return []

    with open(ARCHIVO_HAMBURGESAS, 'r', encoding='utf-8') as f:
        contenido = f.read().strip()
        if not contenido:
            return []
        try:
            return json.loads(contenido)
        except json.JSONDecodeError:
            print("⚠️ Error: el archivo de libros no contiene un JSON válido.")
            return []

def obtener_ultimo_id():
    """Obtiene el último ID de los libros existentes"""
    hamburgesas = cargar_hamburgesas()
    return max(hamburguesa['id'] for hamburguesa in hamburgesas ) if hamburgesas else 0

def registrar_hamburguesa():
    """Registra un nuevo libro con validaciones e ID único."""
    hamburgesas = leer_json(ARCHIVO_HAMBURGESAS)
    
    print("\n=== REGISTRAR NUEVA HAMBURGUESA===")
    
    # Generar ID único incremental
    nuevo_id = obtener_ultimo_id() + 1
    print(f"\nID asignado a este libro: {nuevo_id}\n")

    while True:
        # Validación del nombre del libro
        nombre_hamburguesa = input("Ingresa el nombre del ingrediente: ").strip().lower()
        if not nombre_hamburguesa:
            print("Error: El nombre no puede estar vacío")
            continue
        if any(hamburgesa["nombre"].lower() == nombre_hamburguesa.lower() for hamburgesa in hamburgesas):            
            print("Error: Este título ya existe. Ingrese uno nuevo.")
            continue
        elif any(caracter.isdigit() for caracter in nombre_hamburguesa):
            print("Error: El nombre no puede contener números")
            continue

        categoria = input("Ingresa la categoria de la hamburguesa: ").strip().lower()
        if not categoria:
            print("Error: El nombre no puede estar vacío")
            continue
        elif any(caracter.isdigit() for caracter in categoria):
            print("Error: El nombre no puede contener números")
            continue
        ingredientes= input("Ingresa los ingredientes de la hamburguesa: ").strip().lower()
        if not ingredientes:
            print("Error: El nombre no puede estar vacío")
            continue
        elif any(caracter.isdigit() for caracter in ingredientes):
            print("Error: El nombre no puede contener números")
            continue

        precio_categoria = float(input("Ingresa el valor del ingrediente: ")).strip()
        if not precio_categoria:
            print("Error: El precio no puede estar vacío")
            continue
        chef = input("Ingresa el chef de la hamburguesa: ").strip().lower()
        if not chef :
            print("Error: El nombre no puede estar vacío")
            continue
        elif any(caracter.isdigit() for caracter in chef):
            print("Error: El nombre no puede contener números")
            continue
       
        
        # Guardar el libro con ID
        nueva_hamburgesa = {
            "id": nuevo_id,
            "nombre": nombre_hamburguesa,
            "descripcion": categoria,
            "ingredientes": ingredientes,
            "precio": precio_categoria,
            "chef": chef
        }
        agregar_diccionario_a_json(ARCHIVO_HAMBURGESAS, nueva_hamburgesa)
        print(f"\nLibro '{nombre_hamburguesa}' registrado exitosamente con ID {nuevo_id}.")
        break
        
def ver_categoria_por_peliculas():
    """Muestra películas filtradas por un género específico"""
    peliculas = leer_json(ARCHIVO_PELICULAS)

    if not peliculas:
        print("\nNo hay películas registradas")
        return
        
    # Obtenemos todos los géneros disponibles (sin repetir)
    generos_disponibles = sorted({pelicula["genero"] for pelicula in peliculas})
        
    print("\n=== FILTRAR POR GÉNERO ===")
    print(f"Géneros disponibles: {', '.join(generos_disponibles)}")
        
    while True:
        genero = input("\nIngrese el género que desea ver (o '0' para cancelar): ").strip().title()
        
        if genero == "0":
            return
        if not genero:
            print("Error: Debe ingresar un género")
            continue
        
        # Buscamos coincidencias
        peliculas_filtradas = [p for p in peliculas if p["genero"].lower() == genero.lower()]
        
        if not peliculas_filtradas:
            print(f"\nNo se encontraron películas del género '{genero}'. Intente con otro.")
            continue
        
        # Mostramos resultados
        print(f"\n=== PELÍCULAS DEL GÉNERO {genero.upper()} ===")
        print(f"{'Título':<25} {'Director':<25}")
        print("-" * 50)
        for pelicula in peliculas_filtradas:
            print(f"{pelicula['titulo']:<25} {pelicula['director']:<25}")
        print(f"\nTotal encontrados: {len(peliculas_filtradas)}")
        break