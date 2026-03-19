class Persona:
    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre

class Usuario(Persona):
    def __init__(self, id, nombre):
        super().__init__(id, nombre)
        self.prestamos = []
        self.limitePrestamos = 3

    def realizarPrestamo(self, prestamo):
        self.prestamos.append(prestamo)
        print("Prestamo realizado")

    def historial(self):
        for p in self.prestamos:
            print("Prestamo:", p.idPrestamo)

class Bibliotecario(Persona):
    def aprobarPrestamo(self, prestamo):
        prestamo.estado = "APROBADO"

    def gestionarPrestamo(self):
        print("Gestionando prestamo")

    def transferirMaterial(self, sucursal):
        print("Material transferido a:", sucursal.nombre)

class Material:
    def __init__(self, idMaterial, titulo, año):
        self.idMaterial = idMaterial
        self.titulo = titulo
        self.año = año

class Libro(Material):

    def __init__(self, idMaterial, titulo, año, autor):
        super().__init__(idMaterial, titulo, año)
        self.autor = autor
        self.isbn = ""
        self.genero = ""

class Revista(Material):
    def __init__(self, idMaterial, titulo, año, edicion):
        super().__init__(idMaterial, titulo, año)
        self.edicion = edicion
        self.periodicidad = ""

class MaterialDigital(Material):
    def __init__(self, idMaterial, titulo, año, tipoArchivo):
        super().__init__(idMaterial, titulo, año)
        self.tipoArchivo = tipoArchivo
        self.urlDescarga = ""
        self.tamañoMB = 0

class Sucursal:
    def __init__(self, idSucursal, nombre):
        self.idSucursal = idSucursal
        self.nombre = nombre
        self.catalogoLocal = []
    def agregarMaterial(self, material):
        self.catalogoLocal.append(material)

class Prestamo:
    def __init__(self, idPrestamo):
        self.idPrestamo = idPrestamo
        self.materiales = []
        self.estado = "PENDIENTE"
        self.usuario = None
        self.fechaInicio = ""
        self.fechaDevolucion = ""
    def agregarMaterial(self, material):
        self.materiales.append(material)
    def mostrar(self):
        print("Prestamo:", self.idPrestamo)
        print("Estado:", self.estado)
        print("Materiales:")
        for m in self.materiales:
            print("-", m.titulo)

class Penalizacion:
    def __init__(self, monto, motivo):
        self.monto = monto
        self.motivo = motivo
        self.pagada = False
    def calcularMulta(self):
        print("Multa calculada:", self.monto)
    def bloquearUsuario(self):
        print("Usuario bloqueado")

class Catalogo:
    def __init__(self):
        self.materiales = []
    def agregarMaterial(self, material):
        self.materiales.append(material)
    def buscarPorAutor(self, autor):
        for m in self.materiales:
            if hasattr(m, "autor") and m.autor == autor:
                print("Encontrado:", m.titulo)

    def buscarEnTodasSucursales(self, titulo):
        for m in self.materiales:
            if m.titulo == titulo:
                print("Encontrado:", m.titulo)