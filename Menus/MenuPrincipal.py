from Herencia1.dispositivoMecatronico import DispositivoMecatronico
from Herencia2.actuador import Actuador
from Herencia2.sensor import Sensor

def menuPrincipal():
    sensor1= Sensor("Sensor de temperatura", "D001", "5V", "Temperatura")
    actuador1 =Actuador("Motor electrico", "D002", "24V", " Motor")
    
    sensor1.encender()
    sensor1.mostrarInformacion()
    sensor1.leerDato()
    
    print()
    
    actuador1.encender()
    actuador1.mostrarInformacion()
    actuador1.ejecutarAccion()