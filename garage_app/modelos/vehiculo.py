class Vehiculo:
    def __init__(self, placa: str, marca: str, propietario: str):
        self.placa = placa.strip().upper()
        self.marca = marca.strip().title()
        self.propietario = propietario.strip().title()

    def __str__(self):
        return f"{self.placa:10} | {self.marca:18} | {self.propietario}"

    def to_dict(self):
        """Útil si más adelante quieres guardar en JSON o archivo"""
        return {
            "placa": self.placa,
            "marca": self.marca,
            "propietario": self.propietario
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            placa=data["placa"],
            marca=data["marca"],
            propietario=data["propietario"]
        )