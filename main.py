from utils.screenControllers import*
from utils.menus import *
from controllers.hamburgesas import*
from controllers.ingredientes import*
from controllers.categorias import*
from controllers.chef import*
from controllers.buscar import*
from controllers.editar import*
from controllers.eliminar import*
def main():
    while True:
        limpiar_pantalla()
        print(menu_principal)
        opcion = input("Seleccione una opción: ").strip().lower()

        if opcion == "1":  # Menú registrar elementos
            while True:
                limpiar_pantalla()
                print(anadir_elemento)
                opcion = input("Seleccione una opción: ").strip().lower()

                if opcion == "1":
                    registrar_hamburguesa()
                elif opcion == "2":
                    registrar_ingredientes()
                elif opcion == "3":
                    registrar_categoria()
                elif opcion == "4":
                    registrar_chef()
                elif opcion == "5":
                    break
                else:
                    print("Opción inválida. Intente de nuevo.")
                
                pausar_pantalla()

        elif opcion == "2":  # buscar elementos
            while True:
                limpiar_pantalla()
                print(buscar_elemento)
                opcion = input("Seleccione una opción: ").strip()

                if opcion == "1":
                    tipo = "nombre"
                    termino = input(f"Ingrese el {tipo} a buscar: ").lower().strip()    
                    buscar(termino, tipo)
                elif opcion == "2":
                    tipo = "nombre"
                    termino = input(f"Ingrese el {tipo} a buscar: ").lower().strip()            
                    buscar(termino, tipo)
                elif opcion == "3":
                    tipo = "nombre"
                    termino = input(f"Ingrese el {tipo} a buscar: ").lower().strip()
                    buscar(termino, tipo)
                elif opcion == "4":
                    tipo = "nombre"
                    termino = input(f"Ingrese el {tipo} a buscar: ").lower().strip()
                    buscar(termino, tipo)
                elif opcion == "5":
                    break
                else:
                    print("Opción inválida. Intente de nuevo.")
                
                pausar_pantalla()
        
        elif opcion == "3":  # editar los elementos
            while True:
                limpiar_pantalla()
                print(editar_elemento)
                opcion = input("Seleccione una opción: ").strip().lower()

                if opcion == "1":
                    tipo = "nombre"
                    termino= str(input(f"Ingrese el {tipo} a editar:  ")).lower().strip()
                    nuevo_dato=str(input(f"ingresa el nuevo {tipo}: ")).lower().strip()
                    editar(termino, nuevo_dato, tipo)
                elif opcion == "2":
                    tipo= "autor"
                    termino= str(input(f"Ingrese el {tipo} a editar:  ")).lower().strip()
                    nuevo_dato=str(input(f"ingresa el nuevo {tipo}: ")).lower().strip()
                    editar(termino, nuevo_dato, tipo)
                elif opcion == "3":
                    tipo= "genero"
                    termino= str(input(f"Ingrese el {tipo} a editar:  ")).lower().strip()
                    nuevo_dato=str(input(f"ingresa el nuevo {tipo}")).lower().strip()
                    editar(termino, nuevo_dato, tipo)
                elif opcion == "4":
                    tipo= "valoracion"
                    termino= str(input(f"Ingrese el {tipo} a editar:  ")).lower().strip()
                    nuevo_dato=str(input(f"ingresa el nuevo {tipo}: ")).lower().strip()
                    editar(termino, nuevo_dato, tipo)
                elif opcion == "5":
                    break
                else:
                    print("Opción inválida. Intente de nuevo.")
                
                pausar_pantalla()

        elif opcion == "5":  # eliminar los elementos
            while True:
                limpiar_pantalla()
                print(eliminar_elemento )
                opcion = input("Seleccione una opción: ")

             
                if opcion == "1":
                        tipo = "nombre"
                        archivo = archivo_hamburguesas
                        termino= input("Ingrese el titulo que quieras eliminar: ").lower().strip()
                        eliminar(termino, tipo, archivo)
                elif opcion == "2":
                        tipo = "nombre"
                        archivo = archivo_chef
                        termino= input("Ingrese el titulo que quieras eliminar: ").lower().strip()
                        eliminar(termino, tipo, archivo)
                elif opcion == "3":
                        tipo = "nombre"
                        archivo = archivo_categorias
                        termino= input("Ingrese el titulo que quieras eliminar: ").lower().strip()
                        print(termino)
                        eliminar(termino, tipo, archivo)

                elif opcion == "4":
                        tipo = "nombre"
                        archivo = archivo_ingredientes
                        termino= input("Ingrese el titulo que quieras eliminar: ").lower().strip()
                        print(termino)
                        eliminar(termino, tipo, archivo)
                else:
                        print("Ingrese una opción valida")

        elif opcion == "6":  #ver elementos por categoria
            while True:
                limpiar_pantalla()
                print(listar_elemento)
                opcion = input("Seleccione una opción: ").strip().lower()

                if opcion == "1":
                    ver_por_categoria_libros()
                    
                elif opcion == "2":
                    ver_categoria_por_peliculas()
                elif opcion == "3":
                    ver_categoria_por_musica()
                elif opcion == "4":
                    break
                else:
                    print("Opción inválida. Intente de nuevo.")
                
                pausar_pantalla()
        elif opcion == "7":  # Salir del programa
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Intente de nuevo.")
            pausar_pantalla()

if __name__ == "__main__":
    main()