
from abc import ABC, abstractmethod


class Notificacion(ABC):
    @abstractmethod
    def enviar(self, destinatario, mensaje):
        pass


class CorreoElectronico(Notificacion):
    def enviar(self, destinatario, mensaje):
        print(f"Correo enviado a {destinatario}: {mensaje}")


class SMS(Notificacion):
    def enviar(self, destinatario, mensaje):
        print(f"SMS enviado a {destinatario}: {mensaje}")


class FabricaNotificacion(ABC):
    @abstractmethod
    def crear_notificacion(self):
        pass


class FabricaCorreo(FabricaNotificacion):
    def crear_notificacion(self):
        return CorreoElectronico()


class FabricaSMS(FabricaNotificacion):
    def crear_notificacion(self):
        return SMS()
