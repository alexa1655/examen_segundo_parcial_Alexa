from Herencia1.dispositivoMecatronico import DispositivoMecatronico

class Sensor(DispositivoMecatronico):
    def __init__(self, nombre, codigo, voltajeOperacion, tipoSensor):
        super().__init__(nombre,codigo,voltajeOperacion)
        self.tipoSensor=tipoSensor
    
    
    def leerDato(self):
        print("Tipo de sensor:", self.tipoSensor)
        print("Lectura realizada: 25°C")
       
    def mostrarInformacion(self):
        super().mostrarInformacion()
        print("Tipo de sensor:", self.tipoSensor)