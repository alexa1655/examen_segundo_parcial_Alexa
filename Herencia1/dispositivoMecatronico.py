
class DispositivoMecatronico(object):
    def __init__(self, nombre, codigo, voltajeOperacion):
        self.nombre=nombre
        self.codigo=codigo
        self.voltajeOperacion=voltajeOperacion
        self.esatdo="Inactivo"
        
    def __str__(self):
        return self.nombre+" \n"+ self.codigo+" \n"+ self.voltajeOperacion+" \n"+ self.esatdo 
    
    
    def encender(self):
        self.estado="Activo"
        
    def apagar(self):
        self.esatdo="Inactivo"
        
    def mostrarInformacion(self):
        print("Dispositivo: ", self.nombre)
        print("Codigo: ", self.codigo)
        print("Voltaje de operacion: : ", self.voltajeOperacion)
        print("Estado: ", self.estado)