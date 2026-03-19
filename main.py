from models import *

def main():

    usuarios = [
        Usuario(1,"Sheldon"),
        Usuario(2,"Mary"),
        Usuario(3,"Peter"),
        Usuario(4,"Sisi"),
        Usuario(5,"Alonso"),
        Usuario(6,"Freddy"),
        Usuario(7,"Nedd"),
        Usuario(8,"Andres"),
        Usuario(9,"Diego"),
        Usuario(10,"Dylan"),
    ]

    bibliotecarios = [
        Bibliotecario(1,"Emily"),
        Bibliotecario(2,"Anahi"),
        Bibliotecario(3,"Luisa"),
        Bibliotecario(4,"Leonard"),
        Bibliotecario(5,"Raj")]

    materiales = [
        Libro(1,"Cien años de soledad",1967,"Gabriel García Marquez"),
        Libro(2,"Don Quijote de la Mancha",1605,"Miguel de Cervantes"),
        Libro(3,"El Principito",1943,"Antonie de Saint-Exupery"),
        Libro(4,"El Señor de los Anillos",1954,"J.R.R. Tolkien"),
        Libro(5,"Fahrenheit 451",1953,"Ray Bradbury"),
        Revista(6,"National Geographic",2024,"Mensual"),
        Revista(7,"Time",2025,"Semanal"),
        Revista(8,"Forbes",2025,"Mensual"),
        Revista(9,"Scientific American",2024,"Mensual"),
        Revista(10,"The Economist",2025,"Semanal"),
    ]

    prestamos = [
        Prestamo(1),
        Prestamo(2),
        Prestamo(3)
    ]

    prestamos[0].agregarMaterial(materiales[0])
    prestamos[1].agregarMaterial(materiales[2])
    prestamos[2].agregarMaterial(materiales[1])

    usuarios[0].realizarPrestamo(prestamos[0])
    usuarios[1].realizarPrestamo(prestamos[1])

    while True:

        print("\n----------- Menu -----------")
        print("1. Ver usuarios")
        print("2. Ver bibliotecarios")
        print("3. Ver materiales")
        print("4. Ver prestamos")
        print("5. Ver historial")
        print("6. Salir")

        opcion = input("Selecciona una opcion: ")

        ejecutar_opcion(opcion, usuarios, bibliotecarios, materiales, prestamos)


def ejecutar_opcion(opcion, usuarios, bibliotecarios, materiales, prestamos):

    if opcion == "1":
        print("\nUsuarios:")
        for u in usuarios:
            print(u.nombre)
        return

    if opcion == "2":
        print("\nBibliotecarios:")
        for b in bibliotecarios:
            print(b.nombre)
        return

    if opcion == "3":
        print("\nMateriales:")
        for m in materiales:
            print(m.titulo)
        return

    if opcion == "4":
        print("\nPrestamos:")
        for p in prestamos:
            p.mostrar()
        return

    if opcion == "5":
        print("\nHistorial:")
        for u in usuarios:
            print(f"\nUsuario: {u.nombre}")
            u.historial()
        return

    if opcion == "6":
        print("Fin del programa")
        exit()

    print("Opcion no valida")

main()