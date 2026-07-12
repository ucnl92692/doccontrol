from datetime import datetime

# Representa la ubicación física de un documento dentro del archivo.


class Ubicacion:
    def __init__(self, estante: str, caja: str, carpeta: str):
        self.estante = estante
        self.caja = caja
        self.carpeta = carpeta

    def __str__(self):
        return f"Estante: {self.estante}, Caja: {self.caja}, Carpeta: {self.carpeta}"


# Modelo de un documento físico (Clase Padre).
class DocumentoFisico:
    def __init__(self, id_doc: str, empresa: str, fecha_doc: datetime, tema: str, ubicacion: Ubicacion):
        self.id_doc = id_doc
        self.empresa = empresa
        self.fecha_doc = fecha_doc  # Fecha de creación/documento
        self.tema = tema
        self.ubicacion = ubicacion
        self.__status = "archivado"
        self.__usuario_prestamo = None
        # Fecha de la última operación (préstamo/devolución)
        self.fecha_op = None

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
            print(
                f"[AVISO] El documento {self.id_doc} ya se encuentra en el archivo.")

    def mostrar_informacion(self):
        fecha_formateada = self.fecha_doc.strftime('%d/%m/%Y')
        print(f"[{self.id_doc}] {self.tema} ({self.empresa} - {fecha_formateada})")
        print(f"   Ubicación -> {self.ubicacion}")
        print(f"   Estado: {self.__status.upper()}")

        # Muestra la fecha de la última operación si existe
        if self.fecha_op:
            print(
                f"   Última operación: {self.fecha_op.strftime('%d/%m/%Y %H:%M')}")

        if self.__status == "prestado":
            print(f"   Poseedor actual: {self.__usuario_prestamo}")
        print("-" * 50)


# ==========================================
# NUEVA SUBCLASE: PLANOS (Clase Hija)
# ==========================================
class Planos(DocumentoFisico):
    def __init__(self, id_doc: str, empresa: str, fecha_doc: datetime, tema: str, ubicacion: Ubicacion, tipo_plano: str, titulo: str):
        # Invocamos al constructor de la clase padre (DocumentoFisico)
        super().__init__(id_doc, empresa, fecha_doc, tema, ubicacion)
        # Atributos específicos de la clase hija
        self.tipo_plano = tipo_plano
        self.titulo = titulo

    # Sobrescribimos el método para incluir los nuevos atributos al mostrar la info
    def mostrar_informacion(self):
        fecha_formateada = self.fecha_doc.strftime('%d/%m/%Y')
        print(
            f"[{self.id_doc}] PLANO: {self.titulo} | {self.tema} ({self.empresa} - {fecha_formateada})")
        print(f"   Tipo de Plano: {self.tipo_plano}")
        print(f"   Ubicación -> {self.ubicacion}")
        # Accedemos al estado a través del método heredado o mostrando las propiedades heredadas
        # Como __status es privado en el padre, se puede acceder indirectamente o adaptarlo.
        # Para mantener el formato limpio, llamamos a la lógica base de impresión si es necesario,
        # o usamos name mangling si requerimos el valor exacto:
        print(f"   Estado: {self._DocumentoFisico__status.upper()}")

        if self.fecha_op:
            print(
                f"   Última operación: {self.fecha_op.strftime('%d/%m/%Y %H:%M')}")

        if self._DocumentoFisico__status == "prestado":
            print(
                f"   Poseedor actual: {self._DocumentoFisico__usuario_prestamo}")
        print("-" * 50)


# Gestiona la colección de documentos.
class ArchivoDigital:
    def __init__(self):
        self.inventario = []

    def registrar_documento(self, nuevo_documento: DocumentoFisico):
        self.inventario.append(nuevo_documento)
        print(f"[REGISTRO] Documento/Plano {nuevo_documento.id_doc} guardado.")

    def buscar_por_empresa(self, nombre_empresa: str):
        print(f"\n[BÚSQUEDA] Filtrando: '{nombre_empresa}'")
        encontrados = [
            d for d in self.inventario if d.empresa.lower() == nombre_empresa.lower()]
        if not encontrados:
            print("❌ No se encontraron documentos.")
        for doc in encontrados:
            doc.mostrar_informacion()


# --- MENÚ INTERACTIVO MIGRADO Y ADAPTADO ---
if __name__ == "__main__":
    archivo_central = ArchivoDigital()

    # Datos de prueba (Un documento general y un Plano)
    doc_prueba = DocumentoFisico(
        "DOC-001", "ACME Corp", datetime(2026, 1, 15), "Contratos", Ubicacion("A", "10", "F-01"))
    plano_prueba = Planos("PLN-002", "Constructora Alfa", datetime(2026, 3, 20), "Infraestructura",
                          Ubicacion("B", "05", "P-03"), "Estructural", "Plano Cimientos Bloque A")

    archivo_central.registrar_documento(doc_prueba)
    archivo_central.registrar_documento(plano_prueba)

    while True:
        print("\n--- SISTEMA DE CONTROL ---")
        print("1. Registrar Documento | 2. Registrar Plano | 3. Prestar | 4. Devolver | 5. Buscar | 6. Inventario | 7. Salir")
        opcion = input("Seleccione: ").strip()

        if opcion in ["1", "2"]:
            id_doc = input("ID: ")
            empresa = input("Empresa: ")
            fecha_input = input("Fecha (DD/MM/AAAA): ")
            try:
                fecha_doc = datetime.strptime(fecha_input, "%d/%m/%Y")
            except:
                fecha_doc = datetime.now()
            tema = input("Tema: ")
            pos = Ubicacion(input("Estante: "), input(
                "Caja: "), input("Carpeta: "))

            if opcion == "1":
                archivo_central.registrar_documento(
                    DocumentoFisico(id_doc, empresa, fecha_doc, tema, pos))
            elif opcion == "2":
                tipo_plano = input(
                    "Tipo de Plano (Ej: Eléctrico, Estructural): ")
                titulo = input("Título del Plano: ")
                archivo_central.registrar_documento(
                    Planos(id_doc, empresa, fecha_doc, tema, pos, tipo_plano, titulo))

        elif opcion in ["3", "4"]:
            id_b = input("ID del documento/plano: ")
            doc = next(
                (d for d in archivo_central.inventario if d.id_doc == id_b), None)
            if doc:
                if opcion == "3":
                    doc.prestar(input("Nombre del usuario: "))
                else:
                    doc.devolver()
            else:
                print("❌ No encontrado.")

        elif opcion == "5":
            archivo_central.buscar_por_empresa(input("Empresa: "))
        elif opcion == "6":
            for d in archivo_central.inventario:
                d.mostrar_informacion()
        elif opcion == "7":
            break
