class vehiculo:
    def __init__(self, VINchasis, VINmotor,fechafabri):
        self._VINchasis = VINchasis
        self._VINmotor = VINmotor
        self._fechafabri = fechafabri 


    @property
    def VINchasis(self):
        return self._VINchasis 

    @property
    def VINmotor(self):
        return self._VINmotor

    @property
    def fechafabri(self):
        return self._fechafabri

    @VINchasis.setter
    def VINchasis(self, newchasis: str):
        self._VINchasis = newchasis 

    @VINmotor.setter
    def VINmotor(self, newmotor: str):
        self._VINmotor = newmotor

    @fechafabri.setter
    def fechafabri(self, newfecha: str):
        self._fechafabri = newfecha
