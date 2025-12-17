# Sistema de Reservas de Hotel
# Ejemplo del Mundo Real usando Programación Orientada a Objetos (POO)

class Cliente:
    """
    Clase que representa a un cliente del hotel
    """
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula


class Habitacion:
    """
    Clase que representa una habitación del hotel
    """
    def __init__(self, numero, tipo, precio):
        self.numero = numero
        self.tipo = tipo
        self.precio = precio
        self.disponible = True

    def reservar(self):
        self.disponible = False

    def liberar(self):
        self.disponible = True


class Reserva:
    """
    Clase que representa una reserva hecha por un cliente
    """
    def __init__(self, cliente, habitacion, dias):
        self.cliente = cliente
        self.habitacion = habitacion
        self.dias = dias

    def calcular_total(self):
        return self.habitacion.precio * self.dias


# ----------- Uso del sistema -----------

# Crear cliente
cliente1 = Cliente("Adan Córdova", "0999495596")

# Crear habitación
habitacion1 = Habitacion(101, "Doble", 50)

# Verificar disponibilidad y hacer reserva
if habitacion1.disponible:
    reserva1 = Reserva(cliente1, habitacion1, 3)
    habitacion1.reservar()
    print("Reserva realizada con éxito")
    print("Cliente:", reserva1.cliente.nombre)
    print("Habitación:", reserva1.habitacion.numero)
    print("Total a pagar: $", reserva1.calcular_total())
else:
    print("La habitación no está disponible")
