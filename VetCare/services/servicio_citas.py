
class ServicioCitas:

    def __init__(self, repositorio, sujeto):
        self.repositorio = repositorio
        self.sujeto = sujeto

    def registrar_cita(self, cita):
        identificador = self.repositorio.guardar(cita)

        self.sujeto.notificar(
            f"Nueva cita registrada. Número: {identificador}"
        )

        return identificador

    def consultar_citas(self):
        return self.repositorio.obtener_todos()

    def cancelar_cita(self, identificador):
        resultado = self.repositorio.eliminar(identificador)

        if resultado:
            self.sujeto.notificar(
                f"La cita número {identificador} fue cancelada."
            )

        return resultado
