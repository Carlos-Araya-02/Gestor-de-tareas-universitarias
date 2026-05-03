class Usuario:
    def __init__(self, nombre_usuario):
        self.nombre_usuario = nombre_usuario

    def __str__(self):
        return f"Usuario: {self.nombre_usuario}"


class Tarea:
    def __init__(self, numero_actividad, descripcion, estado, tipo_actividad, observaciones, fecha_registro, usuario):
        self.numero_actividad = numero_actividad
        self.descripcion = descripcion
        self.estado = estado
        self.tipo_actividad = tipo_actividad
        self.observaciones = observaciones
        self.fecha_registro = fecha_registro
        self.usuario = usuario

    def __str__(self):
        return (f"Tarea Nº: {self.numero_actividad}, Descripción: {self.descripcion}, Estado: {self.estado}, "
                f"Tipo de Actividad: {self.tipo_actividad}, Observaciones: {self.observaciones}, "
                f"Fecha de Registro: {self.fecha_registro}, Registrado por: {self.usuario.nombre_usuario}")


class GestionTareasApp:
    def __init__(self):
        self.tareas = {}
        self.usuarios = {}

    def agregar_usuario(self):
        nombre_usuario = input("Ingrese el nombre del usuario que registra la tarea: ")
        if nombre_usuario not in self.usuarios:
            nuevo_usuario = Usuario(nombre_usuario)
            self.usuarios[nombre_usuario] = nuevo_usuario
            print(f"Usuario {nombre_usuario} registrado exitosamente.")
        else:
            print(f"El usuario {nombre_usuario} ya está registrado.")

    def agregar_tarea(self):
        numero_actividad = input("Ingrese el número de actividad: ")
        descripcion = input("Ingrese la descripción de la tarea: ")
        estado = input("Ingrese el estado de la tarea (Pendiente/Completada): ")
        tipo_actividad = input("Ingrese el tipo de actividad: ")
        observaciones = input("Ingrese las observaciones de la tarea: ")
        fecha_registro = input("Ingrese la fecha de registro (YYYY-MM-DD): ")
        nombre_usuario = input("Ingrese el nombre del usuario que registra la tarea: ")

        if nombre_usuario in self.usuarios:
            nuevo_usuario = self.usuarios[nombre_usuario]
            nueva_tarea = Tarea(numero_actividad, descripcion, estado, tipo_actividad, observaciones, fecha_registro, nuevo_usuario)
            self.tareas[numero_actividad] = nueva_tarea
            print(f"Tarea {numero_actividad} registrada exitosamente.")
        else:
            print(f"Usuario {nombre_usuario} no registrado. Agregue el usuario primero.")

    def modificar_tarea(self):
        numero_actividad = input("Ingrese el número de actividad a modificar: ")
        if numero_actividad in self.tareas:
            tarea = self.tareas[numero_actividad]
            descripcion = input(f"Ingrese la nueva descripción (anterior: {tarea.descripcion}): ") or tarea.descripcion
            estado = input(f"Ingrese el nuevo estado (anterior: {tarea.estado}): ") or tarea.estado
            tipo_actividad = input(f"Ingrese el nuevo tipo de actividad (anterior: {tarea.tipo_actividad}): ") or tarea.tipo_actividad
            observaciones = input(f"Ingrese las nuevas observaciones (anterior: {tarea.observaciones}): ") or tarea.observaciones
            tarea.descripcion = descripcion
            tarea.estado = estado
            tarea.tipo_actividad = tipo_actividad
            tarea.observaciones = observaciones
            print(f"Tarea {numero_actividad} modificada exitosamente.")
        else:
            print(f"Tarea {numero_actividad} no encontrada.")

    def eliminar_tarea(self):
        numero_actividad = input("Ingrese el número de actividad a eliminar: ")
        if numero_actividad in self.tareas:
            del self.tareas[numero_actividad]
            print(f"Tarea {numero_actividad} eliminada exitosamente.")
        else:
            print(f"Tarea {numero_actividad} no encontrada.")

    def consultar_tareas(self):
        if not self.tareas:
            print("No hay tareas registradas.")
        for tarea in self.tareas.values():
            print(tarea)

    def consultar_usuarios(self):
        if not self.usuarios:
            print("No hay usuarios registrados.")
        for usuario in self.usuarios.values():
            print(usuario)

    def menu(self):
        while True:
            print("\n--- Gestión de Tareas - Universidad San Marcos ---")
            print("1. Agregar usuario")
            print("2. Agregar tarea")
            print("3. Modificar tarea")
            print("4. Eliminar tarea")
            print("5. Consultar tareas")
            print("6. Consultar usuarios")
            print("7. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == '1':
                self.agregar_usuario()
            elif opcion == '2':
                self.agregar_tarea()
            elif opcion == '3':
                self.modificar_tarea()
            elif opcion == '4':
                self.eliminar_tarea()
            elif opcion == '5':
                self.consultar_tareas()
            elif opcion == '6':
                self.consultar_usuarios()
            elif opcion == '7':
                print("Saliendo del sistema...")
                break
            else:
                print("Opción no válida, intente nuevamente.")


# Ejecución del programa
if __name__ == "__main__":
    app = GestionTareasApp()
    app.menu()
