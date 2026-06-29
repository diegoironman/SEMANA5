class Cliente:
    def __init__(self, nombre: str, cedula: str, edad: int, cliente_activo: bool):
        self.nombre = nombre
        self.cedula = cedula
        self.edad = edad
        self.cliente_activo = cliente_activo

    def __str__(self):
        estado = "Activo" if self.cliente_activo else "Inactivo"
        return (
            f"Cliente: {self.nombre} | "
            f"Cédula: {self.cedula} | "
            f"Edad: {self.edad} | "
            f"Estado: {estado}"
        )