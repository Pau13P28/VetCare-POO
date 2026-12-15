
from models.entidades import Propietario, Mascota, Veterinario, Cita
from repositories.repositorio import Repositorio
from services.servicio_citas import ServicioCitas
from patterns.observer import Sujeto, Notificador
from patterns.singleton import Configuracion
from patterns.factory import FabricaCorreo, FabricaSMS


def iniciar_sistema():

    config = Configuracion()
    propietarios = Repositorio()
    mascotas = Repositorio()
    veterinarios = Repositorio()
    citas = Repositorio()

    sujeto = Sujeto()
    sujeto.agregar_observador(Notificador())

    servicio = ServicioCitas(citas, sujeto)

    while True:
        print("\n========== VETCARE ==========")
        print("1. Registrar propietario")
        print("2. Registrar mascota")
        print("3. Registrar veterinario")
        print("4. Agendar cita")
        print("5. Consultar citas")
        print("6. Cancelar cita")
        print("7. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            telefono = input("Teléfono: ")
            correo = input("Correo: ")

            propietarios.guardar(
                Propietario(nombre, telefono, correo)
            )

        elif opcion == "2":
            if not propietarios.obtener_todos():
                print("Primero registre un propietario.")
                continue

            print("Propietarios:")
            for i, p in propietarios.obtener_todos():
                print(i, p.nombre)

            propietario_id = int(input("ID del propietario: "))
            propietario = propietarios.obtener(propietario_id)

            if propietario is None:
                print("Propietario no encontrado.")
                continue

            nombre = input("Nombre de la mascota: ")
            especie = input("Especie: ")
            edad = int(input("Edad: "))

            mascota = Mascota(nombre, especie, edad, propietario)
            propietario.agregar_mascota(mascota)
            mascotas.guardar(mascota)

        elif opcion == "3":
            nombre = input("Nombre del veterinario: ")
            especialidad = input("Especialidad: ")

            veterinarios.guardar(
                Veterinario(nombre, especialidad)
            )

        elif opcion == "4":
            if not mascotas.obtener_todos() or not veterinarios.obtener_todos():
                print("Registre primero mascotas y veterinarios.")
                continue

            for i, m in mascotas.obtener_todos():
                print(i, m.nombre)

            mascota_id = int(input("ID de mascota: "))
            mascota = mascotas.obtener(mascota_id)

            for i, v in veterinarios.obtener_todos():
                print(i, v.nombre)

            veterinario_id = int(input("ID de veterinario: "))
            veterinario = veterinarios.obtener(veterinario_id)

            if mascota is None or veterinario is None:
                print("Datos no encontrados.")
                continue

            fecha = input("Fecha: ")
            hora = input("Hora: ")

            cita = Cita(
                mascota.propietario,
                mascota,
                veterinario,
                fecha,
                hora
            )

            identificador = servicio.registrar_cita(cita)

            print("1. Correo")
            print("2. SMS")
            tipo = input("Tipo de notificación: ")

            fabrica = FabricaCorreo() if tipo == "1" else FabricaSMS()
            notificacion = fabrica.crear_notificacion()

            notificacion.enviar(
                mascota.propietario.correo
                if tipo == "1" else mascota.propietario.telefono,
                f"Cita registrada para {mascota.nombre}"
            )

        elif opcion == "5":
            registros = servicio.consultar_citas()

            if not registros:
                print("No hay citas registradas.")

            for i, cita in registros:
                print(f"\nCódigo: {i}")
                print(cita.mostrar_datos())

        elif opcion == "6":
            identificador = int(input("Código de cita a cancelar: "))
            servicio.cancelar_cita(identificador)

        elif opcion == "7":
            print("Gracias por utilizar VetCare.")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    iniciar_sistema()
