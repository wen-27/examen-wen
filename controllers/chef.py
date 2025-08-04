from utils.screenControllers import *
from utils.helpers import *

ARCHIVO_CHEF= "./data/chef.json"

def cargar_chefs():
    if not os.path.exists(ARCHIVO_CHEF):
        return []

    with open(ARCHIVO_CHEF, 'r', encoding='utf-8') as f:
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
    chefs = cargar_chefs()
    return max(chef['id'] for chef in chefs ) if chefs else 0

def registrar_chef():
    """Registra un nuevo libro con validaciones e ID único."""
    chefs = leer_json(ARCHIVO_CHEF)
    
    print("\n=== REGISTRAR CHEFS ===")
    
    # Generar ID único incremental
    nuevo_id = obtener_ultimo_id() + 1
    print(f"\nID asignado a esta categoria: {nuevo_id}\n")

    while True:
        # Validación del nombre del libro
        nombre_chef = input("Ingresa el nombre del chef : ").strip().lower()
        if not nombre_chef:
            print("Error: El nombre no puede estar vacío")
            continue
        if any(chef["nombre"].lower() == nombre_chef.lower() for chef in chefs):            
            print("Error: Este título ya existe. Ingrese uno nuevo.")
            continue
        elif any(caracter.isdigit() for caracter in nombre_chef):
            print("Error: El nombre no puede contener números")
            continue

        especialidad_chef = input("Ingresa la especialidad del chef: ").strip().lower()
        if not especialidad_chef:
            print("Error: El nombre no puede estar vacío")
            continue
        elif any(caracter.isdigit() for caracter in especialidad_chef):
            print("Error: El nombre no puede contener números")
            continue

        # Guardar el libro con ID
        nuevo_chefs= {
            "id": nuevo_id,
            "nombre": nombre_chef,
            "descripcion": especialidad_chef,
        }
        agregar_diccionario_a_json(ARCHIVO_CHEF, nuevo_chefs)
        print(f"\nLibro '{nombre_chef}' registrado exitosamente con ID {nuevo_id}.")
        break