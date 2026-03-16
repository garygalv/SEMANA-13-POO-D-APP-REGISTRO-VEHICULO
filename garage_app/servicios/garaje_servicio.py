from modelos.vehiculo import Vehiculo

class GarajeServicio:
    def __init__(self):
        # Lista de vehículos (en memoria – no persiste al cerrar)
        self.vehiculos: list[Vehiculo] = []

    def agregar_vehiculo(self, placa: str, marca: str, propietario: str) -> tuple[bool, str]:
        """
        Retorna (éxito: bool, mensaje: str)
        """
        placa = placa.strip().upper()
        if not placa:
            return False, "La placa es obligatoria"

        # Validación simple: evitar duplicados de placa
        if any(v.placa == placa for v in self.vehiculos):
            return False, f"La placa {placa} ya está registrada"

        if not marca.strip():
            return False, "La marca es obligatoria"

        vehiculo = Vehiculo(placa, marca, propietario)
        self.vehiculos.append(vehiculo)
        return True, f"Vehículo {placa} registrado correctamente"

    def obtener_todos(self) -> list[Vehiculo]:
        return self.vehiculos.copy()  # devolvemos copia para no modificar la original accidentalmente

    def cantidad_vehiculos(self) -> int:
        return len(self.vehiculos)