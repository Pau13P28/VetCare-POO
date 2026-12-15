
class Repositorio:

    def __init__(self):
        self.datos = {}
        self.contador = 1

    def guardar(self, objeto):
        identificador = self.contador
        self.datos[identificador] = objeto
        self.contador += 1

        print(f"Registro {identificador} guardado correctamente.")
        return identificador

    def obtener(self, identificador):
        return self.datos.get(identificador)

    def obtener_todos(self):
        return list(self.datos.items())

    def eliminar(self, identificador):
        if identificador in self.datos:
            del self.datos[identificador]
            print("Registro eliminado correctamente.")
            return True

        print("No se encontró el registro.")
        return False
        
