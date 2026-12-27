print("Herencia en POO /Programacion Orientada a Objetos -> 001")
class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

    def arrancar(self):
        return f"{self.marca}: arrancando"

class Moto(Vehiculo):
    def caballito(self):
        return f"{self.marca}: haciendo un caballito"

m = Moto(marca="Yamaha")
print(m.arrancar())
print(m.caballito())

print("\nHerencia en POO /Programacion Orientada a Objetos -> 002  ")

class Empleado:
    def __init__(self, nombreEmpleado, salarioEmpleado):
        self.nombre = nombreEmpleado
        self.salario = float(salarioEmpleado)

    def info(self):
        return f"{self.nombre} cobra {self.salario:.2f}€"


class Manager(Empleado):
    def __init__(self, nombreManager, salarioManager, equipoManger):
        super().__init__(nombreEmpleado=nombreManager, salarioEmpleado=salarioManager)
        self.equipo = list(equipoManger)

    def info(self):
        base = super().info()
        return f"{base} y gestiona {len(self.equipo)} personas"
    
mgr = Manager(nombreManager="Ana", salarioManager=42000, equipoManger=["Luis", "Marta"])
print(mgr.info())

print("\n-----------------------------------------------------------------")
print("Polimorfismos en POO /Programacion Orientada a Objetos -> 002  ")
print("-----------------------------------------------------------------")
class Email:
    def enviar(self, mensaje):
        print(f"Enviando email: {mensaje}")


class SMS:
    def enviar(self, mensaje):
        print(f"Enviando SMS: {mensaje}")


class WhatsApp:
    def enviar(self, mensaje):
        print(f"Enviando WhatsApp: {mensaje}")


def notificar(canales, mensaje):
    for canal in canales:
        canal.enviar(mensaje)


notificar(
    [Email(), SMS(), WhatsApp()],
    "Tu pedido ha sido enviado"
)

print("\n-----------------------------------------------------------------")
print("Abstraciones en  POO /Programacion Orientada a Objetos -> 002  ")
print("-----------------------------------------------------------------")

# Ejemplo de SI usar abstracción

from abc import ABC, abstractmethod

class Pago(ABC):
    @abstractmethod
    def cobrar(self, cantidad):
        pass

# ---------- IMPLEMENTACIONES CORRECTAS ----------

class PagoTarjeta(Pago):
    def cobrar(self, cantidad):
        return f"Cobrado {cantidad}€ con tarjeta"

class PagoBizum(Pago):
    def cobrar(self, cantidad):
        return f"Cobrado {cantidad}€ con Bizum"

# ---------- IMPLEMENTACIONES INCORRECTAS ----------



