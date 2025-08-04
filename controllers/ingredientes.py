from utils.screenControllers import *
from utils.helpers import *

ARCHIVO_INGREDIENTES = "./data/ingredientes.json"

def cargar_ingredientes():
    if not os.path.exists(ARCHIVO_INGREDIENTES):
        return []

    with open(ARCHIVO_INGREDIENTES, 'r', encoding='utf-8') as f:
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
    ingredientes = cargar_ingredientes()
    return max(ingrediente['id'] for ingrediente in ingredientes ) if ingredientes else 0

def registrar_ingredientes():
    """Registra un nuevo libro con validaciones e ID único."""
    ingredientes = leer_json(ARCHIVO_INGREDIENTES)
    
    print("\n=== REGISTRAR NUEVO INGREDIENTE ===")
    
    # Generar ID único incremental
    nuevo_id = obtener_ultimo_id() + 1
    print(f"\nID asignado a este ingrediente: {nuevo_id}\n")

    while True:
        # Validación del nombre del ingrediente
        nombre_ingrediente = input("Ingresa el nombre del ingrediente: ").strip().lower()
        if not nombre_ingrediente:
            print("Error: El nombre no puede estar vacío")
            continue
        if any(ingrediente["nombre"].lower() == nombre_ingrediente.lower() for ingrediente in ingredientes):            
            print("Error: Este título ya existe. Ingrese uno nuevo.")
            continue
        elif any(caracter.isdigit() for caracter in nombre_ingrediente):
            print("Error: El nombre no puede contener números")
            continue

        descripcion_ingrediente = input("Ingresa la descripcion del ingrediente: ").strip().lower()
        if not descripcion_ingrediente:
            print("Error: El nombre no puede estar vacío")
            continue
        elif any(caracter.isdigit() for caracter in descripcion_ingrediente):
            print("Error: El nombre no puede contener números")
            continue

        valor_ingrediente = float(input("Ingresa el valor del ingrediente: ")).strip()
        if not valor_ingrediente:
            print("Error: El nombre no puede estar vacío")
            continue
        
        stock_ingrediente = int(input('ingrese el stock de este ingrediente: ')).srip()
        if not stock_ingrediente:
            print("Error: El nombre no puede estar vacío")
            continue
        
        # Guardar el ingrediente con ID
        nuevo_ingrediente = {
            "id": nuevo_id,
            "nombre": nombre_ingrediente,
            "descripcion": descripcion_ingrediente,
            "valor": valor_ingrediente,
            "stock": stock_ingrediente,
        }
        agregar_diccionario_a_json(ARCHIVO_INGREDIENTES, nuevo_ingrediente)
        print(f"\nLibro '{nombre_ingrediente}' registrado exitosamente con ID {nuevo_id}.")
        break
        
