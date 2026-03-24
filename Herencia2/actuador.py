from Herencia1.dispositivoMecatronico import DispositivoMecatronico 

class Actuador(DispositivoMecatronico):
    def __init__(self, nombre, codigo, voltajeOperacion, tipoActuador):
        super().__init__(nombre,codigo,voltajeOperacion)
        self.tipoActuador=tipoActuador
    
    
    def ejecutarAccion(self):
        print("Tipo de actuador: ", self.tipoActuador)
        print("El actuador esta ejecutando una accion")
        
    def mostrarInformacion(self):
        super().mostrarInformacion()
        print("Tipo de actuador:", self.tipoActuador)  