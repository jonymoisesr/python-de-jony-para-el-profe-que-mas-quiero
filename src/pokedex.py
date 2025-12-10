"""Pokedex en estilo OOP.

Usa las clases `Pokemon` y `Pokedex` en `src/models`.
Permite buscar por numero, agregar nuevos Pokemon y exportar a un .txt.
"""

from typing import Dict
from tabulate import tabulate
from models.pokemon import Pokemon
from models.pokedex import Pokedex


BASE_DATA: Dict[int, Dict[str, object]] = {
    1: {"nombre": "Bulbasaur", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    2: {"nombre": "Ivysaur", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    3: {"nombre": "Venusaur", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    4: {"nombre": "Charmander", "tipos": ["Fuego"], "region": "Kanto"},
    5: {"nombre": "Charmeleon", "tipos": ["Fuego"], "region": "Kanto"},
    6: {"nombre": "Charizard", "tipos": ["Fuego", "Volador"], "region": "Kanto"},
    7: {"nombre": "Squirtle", "tipos": ["Agua"], "region": "Kanto"},
    8: {"nombre": "Wartortle", "tipos": ["Agua"], "region": "Kanto"},
    9: {"nombre": "Blastoise", "tipos": ["Agua"], "region": "Kanto"},
    10: {"nombre": "Caterpie", "tipos": ["Bicho"], "region": "Kanto"},
    11: {"nombre": "Metapod", "tipos": ["Bicho"], "region": "Kanto"},
    12: {"nombre": "Butterfree", "tipos": ["Bicho", "Volador"], "region": "Kanto"},
    13: {"nombre": "Weedle", "tipos": ["Bicho", "Veneno"], "region": "Kanto"},
    14: {"nombre": "Kakuna", "tipos": ["Bicho", "Veneno"], "region": "Kanto"},
    15: {"nombre": "Beedrill", "tipos": ["Bicho", "Veneno"], "region": "Kanto"},
    16: {"nombre": "Pidgey", "tipos": ["Normal", "Volador"], "region": "Kanto"},
    17: {"nombre": "Pidgeotto", "tipos": ["Normal", "Volador"], "region": "Kanto"},
    18: {"nombre": "Pidgeot", "tipos": ["Normal", "Volador"], "region": "Kanto"},
    19: {"nombre": "Rattata", "tipos": ["Normal"], "region": "Kanto"},
    20: {"nombre": "Raticate", "tipos": ["Normal"], "region": "Kanto"},
    21: {"nombre": "Spearow", "tipos": ["Normal", "Volador"], "region": "Kanto"},
    22: {"nombre": "Fearow", "tipos": ["Normal", "Volador"], "region": "Kanto"},
    23: {"nombre": "Ekans", "tipos": ["Veneno"], "region": "Kanto"},
    24: {"nombre": "Arbok", "tipos": ["Veneno"], "region": "Kanto"},
    25: {"nombre": "Pikachu", "tipos": ["Electrico"], "region": "Kanto"},
    26: {"nombre": "Raichu", "tipos": ["Electrico"], "region": "Kanto"},
    27: {"nombre": "Sandshrew", "tipos": ["Tierra"], "region": "Kanto"},
    28: {"nombre": "Sandslash", "tipos": ["Tierra"], "region": "Kanto"},
    29: {"nombre": "NidoranF", "tipos": ["Veneno"], "region": "Kanto"},
    30: {"nombre": "Nidorina", "tipos": ["Veneno"], "region": "Kanto"},
    31: {"nombre": "Nidoqueen", "tipos": ["Veneno", "Tierra"], "region": "Kanto"},
    32: {"nombre": "NidoranM", "tipos": ["Veneno"], "region": "Kanto"},
    33: {"nombre": "Nidorino", "tipos": ["Veneno"], "region": "Kanto"},
    34: {"nombre": "Nidoking", "tipos": ["Veneno", "Tierra"], "region": "Kanto"},
    35: {"nombre": "Clefairy", "tipos": ["Hada"], "region": "Kanto"},
    36: {"nombre": "Clefable", "tipos": ["Hada"], "region": "Kanto"},
    37: {"nombre": "Vulpix", "tipos": ["Fuego"], "region": "Kanto"},
    38: {"nombre": "Ninetales", "tipos": ["Fuego"], "region": "Kanto"},
    39: {"nombre": "Jigglypuff", "tipos": ["Normal", "Hada"], "region": "Kanto"},
    40: {"nombre": "Wigglytuff", "tipos": ["Normal", "Hada"], "region": "Kanto"},
    41: {"nombre": "Zubat", "tipos": ["Veneno", "Volador"], "region": "Kanto"},
    42: {"nombre": "Golbat", "tipos": ["Veneno", "Volador"], "region": "Kanto"},
    43: {"nombre": "Oddish", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    44: {"nombre": "Gloom", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    45: {"nombre": "Vileplume", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    46: {"nombre": "Paras", "tipos": ["Bicho", "Planta"], "region": "Kanto"},
    47: {"nombre": "Parasect", "tipos": ["Bicho", "Planta"], "region": "Kanto"},
    48: {"nombre": "Venonat", "tipos": ["Bicho", "Veneno"], "region": "Kanto"},
    49: {"nombre": "Venomoth", "tipos": ["Bicho", "Veneno"], "region": "Kanto"},
    50: {"nombre": "Diglett", "tipos": ["Tierra"], "region": "Kanto"},
    51: {"nombre": "Dugtrio", "tipos": ["Tierra"], "region": "Kanto"},
    52: {"nombre": "Meowth", "tipos": ["Normal"], "region": "Kanto"},
    53: {"nombre": "Persian", "tipos": ["Normal"], "region": "Kanto"},
    54: {"nombre": "Psyduck", "tipos": ["Agua"], "region": "Kanto"},
    55: {"nombre": "Golduck", "tipos": ["Agua"], "region": "Kanto"},
    56: {"nombre": "Mankey", "tipos": ["Lucha"], "region": "Kanto"},
    57: {"nombre": "Primeape", "tipos": ["Lucha"], "region": "Kanto"},
    58: {"nombre": "Growlithe", "tipos": ["Fuego"], "region": "Kanto"},
    59: {"nombre": "Arcanine", "tipos": ["Fuego"], "region": "Kanto"},
    60: {"nombre": "Poliwag", "tipos": ["Agua"], "region": "Kanto"},
    61: {"nombre": "Poliwhirl", "tipos": ["Agua"], "region": "Kanto"},
    62: {"nombre": "Poliwrath", "tipos": ["Agua", "Lucha"], "region": "Kanto"},
    63: {"nombre": "Abra", "tipos": ["Psiquico"], "region": "Kanto"},
    64: {"nombre": "Kadabra", "tipos": ["Psiquico"], "region": "Kanto"},
    65: {"nombre": "Alakazam", "tipos": ["Psiquico"], "region": "Kanto"},
    66: {"nombre": "Machop", "tipos": ["Lucha"], "region": "Kanto"},
    67: {"nombre": "Machoke", "tipos": ["Lucha"], "region": "Kanto"},
    68: {"nombre": "Machamp", "tipos": ["Lucha"], "region": "Kanto"},
    69: {"nombre": "Bellsprout", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    70: {"nombre": "Weepinbell", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    71: {"nombre": "Victreebel", "tipos": ["Planta", "Veneno"], "region": "Kanto"},
    72: {"nombre": "Tentacool", "tipos": ["Agua", "Veneno"], "region": "Kanto"},
    73: {"nombre": "Tentacruel", "tipos": ["Agua", "Veneno"], "region": "Kanto"},
    74: {"nombre": "Geodude", "tipos": ["Roca", "Tierra"], "region": "Kanto"},
    75: {"nombre": "Graveler", "tipos": ["Roca", "Tierra"], "region": "Kanto"},
    76: {"nombre": "Golem", "tipos": ["Roca", "Tierra"], "region": "Kanto"},
    77: {"nombre": "Ponyta", "tipos": ["Fuego"], "region": "Kanto"},
    78: {"nombre": "Rapidash", "tipos": ["Fuego"], "region": "Kanto"},
    79: {"nombre": "Slowpoke", "tipos": ["Agua", "Psiquico"], "region": "Kanto"},
    80: {"nombre": "Slowbro", "tipos": ["Agua", "Psiquico"], "region": "Kanto"},
    81: {"nombre": "Magnemite", "tipos": ["Electrico", "Acero"], "region": "Kanto"},
    82: {"nombre": "Magneton", "tipos": ["Electrico", "Acero"], "region": "Kanto"},
    83: {"nombre": "Farfetchd", "tipos": ["Normal", "Volador"], "region": "Kanto"},
    84: {"nombre": "Doduo", "tipos": ["Normal", "Volador"], "region": "Kanto"},
    85: {"nombre": "Dodrio", "tipos": ["Normal", "Volador"], "region": "Kanto"},
    86: {"nombre": "Seel", "tipos": ["Agua"], "region": "Kanto"},
    87: {"nombre": "Dewgong", "tipos": ["Agua", "Hielo"], "region": "Kanto"},
    88: {"nombre": "Grimer", "tipos": ["Veneno"], "region": "Kanto"},
    89: {"nombre": "Muk", "tipos": ["Veneno"], "region": "Kanto"},
    90: {"nombre": "Shellder", "tipos": ["Agua"], "region": "Kanto"},
    91: {"nombre": "Cloyster", "tipos": ["Agua", "Hielo"], "region": "Kanto"},
    92: {"nombre": "Gastly", "tipos": ["Fantasma", "Veneno"], "region": "Kanto"},
    93: {"nombre": "Haunter", "tipos": ["Fantasma", "Veneno"], "region": "Kanto"},
    94: {"nombre": "Gengar", "tipos": ["Fantasma", "Veneno"], "region": "Kanto"},
    95: {"nombre": "Onix", "tipos": ["Roca", "Tierra"], "region": "Kanto"},
    96: {"nombre": "Drowzee", "tipos": ["Psiquico"], "region": "Kanto"},
    97: {"nombre": "Hypno", "tipos": ["Psiquico"], "region": "Kanto"},
    98: {"nombre": "Krabby", "tipos": ["Agua"], "region": "Kanto"},
    99: {"nombre": "Kingler", "tipos": ["Agua"], "region": "Kanto"},
    100: {"nombre": "Voltorb", "tipos": ["Electrico"], "region": "Kanto"},
}

ABILITIES: Dict[int, list[str]] = {
    1: ["Overgrow", "Chlorophyll"],
    2: ["Overgrow", "Chlorophyll"],
    3: ["Overgrow", "Chlorophyll"],
    4: ["Blaze", "Solar-Power"],
    5: ["Blaze", "Solar-Power"],
    6: ["Blaze", "Solar-Power"],
    7: ["Torrent", "Rain-Dish"],
    8: ["Torrent", "Rain-Dish"],
    9: ["Torrent", "Rain-Dish"],
    10: ["Shield-Dust", "Run-Away"],
    11: ["Shed-Skin", "Shed-Skin"],
    12: ["Compound-Eyes", "Tinted-Lens"],
    13: ["Shield-Dust", "Run-Away"],
    14: ["Shed-Skin", "Shed-Skin"],
    15: ["Swarm", "Sniper"],
    16: ["Keen-Eye", "Tangled-Feet"],
    17: ["Keen-Eye", "Tangled-Feet"],
    18: ["Keen-Eye", "Big-Pecks"],
    19: ["Run-Away", "Guts"],
    20: ["Guts", "Hustle"],
    21: ["Keen-Eye", "Sniper"],
    22: ["Keen-Eye", "Sniper"],
    23: ["Intimidate", "Shed-Skin"],
    24: ["Intimidate", "Shed-Skin"],
    25: ["Static", "Lightning-Rod"],
    26: ["Static", "Lightning-Rod"],
    27: ["Sand-Veil", "Sand-Rush"],
    28: ["Sand-Veil", "Sand-Rush"],
    29: ["Poison-Point", "Rivalry"],
    30: ["Poison-Point", "Hustle"],
    31: ["Poison-Point", "Sheer-Force"],
    32: ["Poison-Point", "Rivalry"],
    33: ["Poison-Point", "Hustle"],
    34: ["Poison-Point", "Sheer-Force"],
    35: ["Cute-Charm", "Magic-Guard"],
    36: ["Magic-Guard", "Unaware"],
    37: ["Flash-Fire", "Drought"],
    38: ["Flash-Fire", "Drought"],
    39: ["Cute-Charm", "Competitive"],
    40: ["Cute-Charm", "Frisk"],
    41: ["Inner-Focus", "Infiltrator"],
    42: ["Inner-Focus", "Infiltrator"],
    43: ["Chlorophyll", "Run-Away"],
    44: ["Chlorophyll", "Stench"],
    45: ["Chlorophyll", "Effect-Spore"],
    46: ["Effect-Spore", "Damp"],
    47: ["Effect-Spore", "Dry-Skin"],
    48: ["Compound-Eyes", "Tinted-Lens"],
    49: ["Shield-Dust", "Tinted-Lens"],
    50: ["Sand-Veil", "Arena-Trap"],
    51: ["Sand-Veil", "Arena-Trap"],
    52: ["Pickup", "Technician"],
    53: ["Limber", "Technician"],
    54: ["Damp", "Cloud-Nine"],
    55: ["Damp", "Cloud-Nine"],
    56: ["Vital-Spirit", "Defiant"],
    57: ["Vital-Spirit", "Defiant"],
    58: ["Intimidate", "Flash-Fire"],
    59: ["Intimidate", "Flash-Fire"],
    60: ["Water-Absorb", "Damp"],
    61: ["Water-Absorb", "Damp"],
    62: ["Water-Absorb", "Swift-Swim"],
    63: ["Synchronize", "Inner-Focus"],
    64: ["Synchronize", "Inner-Focus"],
    65: ["Synchronize", "Inner-Focus"],
    66: ["Guts", "No-Guard"],
    67: ["Guts", "No-Guard"],
    68: ["Guts", "No-Guard"],
    69: ["Chlorophyll", "Gluttony"],
    70: ["Chlorophyll", "Gluttony"],
    71: ["Chlorophyll", "Gluttony"],
    72: ["Clear-Body", "Liquid-Ooze"],
    73: ["Clear-Body", "Liquid-Ooze"],
    74: ["Rock-Head", "Sturdy"],
    75: ["Rock-Head", "Sturdy"],
    76: ["Rock-Head", "Sturdy"],
    77: ["Run-Away", "Flash-Fire"],
    78: ["Run-Away", "Flash-Fire"],
    79: ["Oblivious", "Own-Tempo"],
    80: ["Oblivious", "Regenerator"],
    81: ["Magnet-Pull", "Sturdy"],
    82: ["Magnet-Pull", "Sturdy"],
    83: ["Keen-Eye", "Defiant"],
    84: ["Run-Away", "Early-Bird"],
    85: ["Run-Away", "Early-Bird"],
    86: ["Thick-Fat", "Hydration"],
    87: ["Thick-Fat", "Hydration"],
    88: ["Stench", "Sticky-Hold"],
    89: ["Stench", "Sticky-Hold"],
    90: ["Shell-Armor", "Skill-Link"],
    91: ["Shell-Armor", "Skill-Link"],
    92: ["Levitate", "Levitate"],
    93: ["Levitate", "Levitate"],
    94: ["Cursed-Body", "Cursed-Body"],
    96: ["Insomnia", "Forewarn"],
    97: ["Insomnia", "Forewarn"],
    98: ["Hyper-Cutter", "Shell-Armor"],
    99: ["Hyper-Cutter", "Sheer-Force"],
    100: ["Soundproof", "Static"],
}


def _dos_habs(habs):
    habs = habs or []
    habs = [h for h in habs if h]
    if len(habs) >= 2:
        return habs[:2]
    if len(habs) == 1:
        return [habs[0], "sin datos"]
    return ["sin datos", "sin datos"]


def cargar_pokedex() -> Pokedex:
    pokedex = Pokedex()
    for numero, datos in BASE_DATA.items():
        habs = _dos_habs(ABILITIES.get(numero))
        pokedex.agregar(Pokemon(numero, datos["nombre"], datos["tipos"], datos["region"], habs))
    return pokedex


def pedir_pokemon_desde_input() -> Pokemon:
    numero = int(input("Numero del Pokemon: "))
    nombre = input("Nombre: ")
    tipos = input("Tipos (separados por coma): ").split(",")
    tipos = [t.strip() for t in tipos if t.strip()]
    region = input("Region: ")
    habs = input("Habilidades (coma, deja vacio si no): ").split(",")
    habs = _dos_habs([h.strip() for h in habs if h.strip()])
    return Pokemon(numero, nombre, tipos, region, habs)


def menu():
    print("\n--- Pokedex OOP ---")
    print("1) Buscar por numero")
    print("2) Agregar nuevo Pokemon")
    print("3) Listar todos")
    print("4) Exportar a pokedex.txt")
    print("5) Salir")


def loop_interactivo():
    pokedex = cargar_pokedex()
    while True:
        menu()
        opcion = input("Elige opcion: ").strip()
        if opcion == "1":
            entrada = input("Numero: ")
            if not entrada.isdigit():
                print("Debes ingresar un numero.")
                continue
            num = int(entrada)
            poke = pokedex.buscar(num)
            if poke:
                fila = [[poke.numero, poke.nombre, "/".join(poke.tipos), poke.region, "/".join(poke.habilidades)]]
                print(tabulate(fila, headers=["Num", "Nombre", "Tipos", "Region", "Habs"], tablefmt="github"))
            else:
                print("No encontrado.")
        elif opcion == "2":
            nuevo = pedir_pokemon_desde_input()
            pokedex.agregar(nuevo)
            print("Agregado.")
        elif opcion == "3":
            ids = pokedex.listar_ids()
            if not ids:
                print("Pokedex vacia.")
            else:
                filas = []
                for i in ids:
                    poke = pokedex.buscar(i)
                    if poke:
                        filas.append([
                            poke.numero,
                            poke.nombre,
                            "/".join(poke.tipos),
                            poke.region,
                            "/".join(poke.habilidades),
                        ])
                print(tabulate(filas, headers=["Num", "Nombre", "Tipos", "Region", "Habs"], tablefmt="github"))
        elif opcion == "4":
            ruta = "pokedex.txt"
            # Exportar como tabla markdown
            ids = pokedex.listar_ids()
            filas = []
            for i in ids:
                poke = pokedex.buscar(i)
                if poke:
                    filas.append([
                        poke.numero,
                        poke.nombre,
                        "/".join(poke.tipos),
                        poke.region,
                        "/".join(poke.habilidades),
                    ])
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(tabulate(filas, headers=["Num", "Nombre", "Tipos", "Region", "Habs"], tablefmt="github"))
            print(f"Exportado a {ruta} (tabla markdown)")
        elif opcion == "5":
            break
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    loop_interactivo()
