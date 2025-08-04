from utils.screenControllers import *
from utils.helpers import *

ARCHIVO_CATEGORIAS = "./data/categorias.json"

def cargar_categorias():
    if not os.path.exists(ARCHIVO_CATEGORIAS):
        return []

    with open(ARCHIVO_CATEGORIAS, 'r', encoding='utf-8') as f:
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
    categorias = cargar_categorias()
    return max(categoria['id'] for categoria in categorias ) if categorias else 0

def registrar_categoria():
    """Registra un nuevo libro con validaciones e ID único."""
    categorias = leer_json(ARCHIVO_CATEGORIAS)
    
    print("\n=== REGISTRAR CATEGORIAS ===")
    
    # Generar ID único incremental
    nuevo_id = obtener_ultimo_id() + 1
    print(f"\nID asignado a esta categoria: {nuevo_id}\n")

    while True:
        # Validación del nombre del libro
        nombre_categoria = input("Ingresa el nombre de la categoria: ").strip().lower()
        if not nombre_categoria:
            print("Error: El nombre no puede estar vacío")
            continue
        if any(categoria["nombre"].lower() == nombre_categoria.lower() for categoria in categorias):            
            print("Error: Este título ya existe. Ingrese uno nuevo.")
            continue
        elif any(caracter.isdigit() for caracter in nombre_categoria):
            print("Error: El nombre no puede contener números")
            continue

        descripcion_categoria = input("Ingresa la descripcion del la siguiente categoria: ").strip().lower()
        if not descripcion_categoria:
            print("Error: El nombre no puede estar vacío")
            continue
        elif any(caracter.isdigit() for caracter in descripcion_categoria):
            print("Error: El nombre no puede contener números")
            continue

        # Guardar el libro con ID
        nuevo_categorias= {
            "id": nuevo_id,
            "nombre": nombre_categoria,
            "descripcion": descripcion_categoria,
        }
        agregar_diccionario_a_json(ARCHIVO_CATEGORIAS, nuevo_categorias)
        print(f"\nLibro '{nombre_categoria}' registrado exitosamente con ID {nuevo_id}.")
        break