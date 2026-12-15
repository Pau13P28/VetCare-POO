
class Configuracion:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super(Configuracion, cls).__new__(cls)
            cls._instancia.nombre_sistema = "VetCare"
            cls._instancia.version = "1.0"
        return cls._instancia
