
from Clases.vehiculo import vehiculo

class automovil(vehiculo):
    def __init__(self,VINchasis,VINmotor,fechafabri,marca,modelo,precio):
        super().__init__(VINchasis,VINmotor,fechafabri)
        self._marca = marca   
        self._modelo = modelo
        self._precio = precio

    @property
    def marca(self):
        return self._marca

    @marca.setter
    def marca(self,marca):
        self._marca=marca

    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self,modelo):
        self._modelo=modelo

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self,precio):
        self._precio=precio


    def obtener_todos_los_atributos(self):
        return (f"VINchasis: {self._VINchasis}\n"
            f"VINmotor: {self._VINmotor}\n"
            f"Fecha fabricación: {self._fechafabri}\n"
            f"Marca: {self._marca}\n"
            f"Modelo: {self._modelo}\n"
            f"Precio: {self._precio}")
