
class Propietario:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        self.mascotas = []

    def agregar_mascota(self, mascota):
        self.mascotas.append(mascota)

    def mostrar_datos(self):
        return (
            f"Propietario: {self.nombre}\n"
            f"Telefono: {self.telefono}\n"
            f"Correo: {self.correo}"
        )


class Mascota:
    def __init__(self, nombre, especie, edad, propietario):
        self.__nombre = nombre
        self.__especie = especie
        self.__edad = edad
        self.__propietario = propietario

    @property
    def nombre(self):
        return self.__nombre

    @property
    def especie(self):
        return self.__especie

    @property
    def edad(self):
        return self.__edad

    @property
    def propietario(self):
        return self.__propietario

    def mostrar_datos(self):
        return (
            f"Mascota: {self.__nombre}\n"
            f"Especie: {self.__especie}\n"
            f"Edad: {self.__edad} años\n"
            f"Propietario: {self.__propietario.nombre}"
        )


class Veterinario:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

    def mostrar_datos(self):
        return (
            f"Veterinario: {self.nombre}\n"
            f"Especialidad: {self.especialidad}"
        )


class Cita:
    def __init__(self, propietario, mascota, veterinario, fecha, hora):
        self.propietario = propietario
        self.mascota = mascota
        self.veterinario = veterinario
        self.fecha = fecha
        self.hora = hora

    def mostrar_datos(self):
        return (
            f"\nMascota: {self.mascota.nombre}\n"
            f"Propietario: {self.propietario.nombre}\n"
            f"Veterinario: {self.veterinario.nombre}\n"
            f"Fecha: {self.fecha}\n"
            f"Hora: {self.hora}"
        )
