from typing import List, Optional

class Pokemon:

    def __init__(self, numero: int, nombre: str, tipos: List[str], region: str, habilidades: Optional[List[str]] = None):
        self.numero = numero
        self.nombre = nombre
        self.tipos = tipos
        self.region = region
        self.habilidades = habilidades or []

    def get_numero(self):
        return self.numero

    def set_numero(self, value):
        self.numero = value

    def get_nombre(self):
        return self.nombre

    def set_nombre(self, value):
        self.nombre = value

    def get_tipos(self):
        return self.tipos

    def set_tipos(self, value):
        self.tipos = value

    def get_region(self):
        return self.region

    def set_region(self, value):
        self.region = value

    def get_habilidades(self):
        return self.habilidades

    def set_habilidades(self, value: List[str]):
        self.habilidades = value


    def __str__(self) -> str:
        tipos_txt = "/".join(self.tipos)
        habs_txt = "/".join(self.habilidades) if self.habilidades else "(sin habilidades)"
        return f"#{self.numero} - {self.nombre} | Tipos: {tipos_txt} | Region: {self.region} | Habs: {habs_txt}"
