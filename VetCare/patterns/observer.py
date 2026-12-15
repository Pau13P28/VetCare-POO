
class Observador:
    def actualizar(self, mensaje):
        pass


class Notificador(Observador):
    def actualizar(self, mensaje):
        print("\n[NOTIFICACIÓN]")
        print(mensaje)


class Sujeto:
    def __init__(self):
        self.observadores = []

    def agregar_observador(self, observador):
        self.observadores.append(observador)

    def notificar(self, mensaje):
        for observador in self.observadores:
            observador.actualizar(mensaje)
