from Clases.automovil import automovil

a = automovil("1HGCM82633A123456", "2HGCM82633A654321", "2023-01-15", "Toyota", "Corolla", 20000)


print("Detalles del Automóvil:")
print(a.obtener_todos_los_atributos())
