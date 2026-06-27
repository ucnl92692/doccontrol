from datetime import datetime

# Representa la ubicación física de un documento dentro del archivo.
class Ubicacion:
    def __init__(self, estante: str, caja: str, carpeta: str):
        self.estante = estante
        self.caja = caja
        self.carpeta = carpeta

    def __str__(self):
        return f"Estante: {self.estante}, Caja: {self.caja}, Carpeta: {self.carpeta}"


# Modelo de un documento físico.
class DocumentoFisico:
    def __init__(self, id_doc: str, empresa: str, fecha_doc: datetime, tema: str, ubicacion: Ubicacion):
        self.id_doc = id_doc
        self.empresa = empresa
        self.fecha_doc = fecha_doc  # Fecha de creación/documento
        self.tema = tema
        self.ubicacion = ubicacion
        self.__status = "archivado"
        self.__usuario_prestamo = None
        self.fecha_op = None  # Fecha de la última operación (préstamo/devolución)

    def prestar(self, usuario: str):
        if self.__status == "archivado":
            self.__status = "prestado"
            self.__usuario_prestamo = usuario
            self.fecha_op = datetime.now()  # Registra fecha de la operación
            print(f"✔️ [ÉXITO] Documento {self.id_doc} prestado a {usuario}.")
        else:
            print(f"❌ [ERROR] El documento {self.id_doc} ya está prestado.")

    def devolver(self):
        if self.__status == "prestado":
            self.__status = "archivado"
            self.__usuario_prestamo = None
            self.fecha_op = datetime.now()  # Registra fecha de la operación
            print(f"[ÉXITO] Documento {self.id_doc} ha sido devuelto.")
        else:
            print(f"[AVISO] El documento {self.id_doc} ya se encuentra en el archivo.")

    def mostrar_informacion(self):
        fecha_formateada = self.fecha_doc.strftime('%d/%m/%Y')
        print(f"[{self.id_doc}] {self.tema} ({self.empresa} - {fecha_formateada})")
        print(f"   Ubicación -> {self.ubicacion}")
        print(f"   Estado: {self.__status.upper()}")
        
        # Muestra la fecha de la última operación si existe
        if self.fecha_op:
            print(f"   Última operación: {self.fecha_op.strftime('%d/%m/%Y %H:%M')}")
            
        if self.__status == "prestado":
            print(f"   Poseedor actual: {self.__usuario_prestamo}")
        print("-" * 50)


# Gestiona la colección de documentos.
class ArchivoDigital:
    def __init__(self):
        self.inventario = []

    def registrar_documento(self, nuevo_documento: DocumentoFisico):
        self.inventario.append(nuevo_documento)
        print(f"[REGISTRO] Documento {nuevo_documento.id_doc} guardado.")

    def buscar_por_empresa(self, nombre_empresa: str):
        print(f"\n[BÚSQUEDA] Filtrando: '{nombre_empresa}'")
        encontrados = [d for d in self.inventario if d.empresa.lower() == nombre_empresa.lower()]
        if not encontrados:
            print("❌ No se encontraron documentos.")
        for doc in encontrados:
            doc.mostrar_informacion()


# --- MENÚ INTERACTIVO ---
if __name__ == "__main__":
    archivo_central = ArchivoDigital()
    
    # Datos de prueba
    doc_prueba = DocumentoFisico("DOC-001", "ACME Corp", datetime(2026, 1, 15), "Contratos", Ubicacion("A", "10", "F-01"))
    archivo_central.registrar_documento(doc_prueba)

    while True:
        print("\n--- SISTEMA DE CONTROL ---")
        print("1. Registrar | 2. Prestar | 3. Devolver | 4. Buscar | 5. Inventario | 6. Salir")
        opcion = input("Seleccione: ").strip()

        if opcion == "1":
            id_doc = input("ID: ")
            empresa = input("Empresa: ")
            fecha_input = input("Fecha (DD/MM/AAAA): ")
            try:
                fecha_doc = datetime.strptime(fecha_input, "%d/%m/%Y")
            except:
                fecha_doc = datetime.now()
            tema = input("Tema: ")
            pos = Ubicacion(input("Estante: "), input("Caja: "), input("Carpeta: "))
            archivo_central.registrar_documento(DocumentoFisico(id_doc, empresa, fecha_doc, tema, pos))

        elif opcion in ["2", "3"]:
            id_b = input("ID del documento: ")
            doc = next((d for d in archivo_central.inventario if d.id_doc == id_b), None)
            if doc:
                if opcion == "2": doc.prestar(input("Nombre del usuario: "))
                else: doc.devolver()
            else: print("❌ No encontrado.")

        elif opcion == "4":
            archivo_central.buscar_por_empresa(input("Empresa: "))
        elif opcion == "5":
            for d in archivo_central.inventario: d.mostrar_informacion()
        elif opcion == "6":
            break