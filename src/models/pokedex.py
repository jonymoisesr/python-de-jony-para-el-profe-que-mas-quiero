from typing import Dict, List, Optional
from .pokemon import Pokemon

class Pokedex:
    """Contenedor OOP para Pokemon."""

    def __init__(self, pokes: Optional[Dict[int, Pokemon]] = None):
        self._data: Dict[int, Pokemon] = pokes or {}

    def agregar(self, pokemon: Pokemon) -> None:
        self._data[pokemon.numero] = pokemon

    def buscar(self, numero: int) -> Optional[Pokemon]:
        return self._data.get(numero)

    def listar_ids(self) -> List[int]:
        return sorted(self._data.keys())

    def exportar_txt(self, ruta: str) -> None:
        with open(ruta, "w", encoding="utf-8") as f:
            for num in self.listar_ids():
                f.write(str(self._data[num]) + "\n")
