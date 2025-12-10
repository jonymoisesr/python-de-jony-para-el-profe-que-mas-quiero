# Pokedex en Python (POO)

Proyecto corto en Python con una pokedex orientada a objetos. Trae un CLI para buscar, agregar y exportar a texto plano.

## Carpetas

- `src/pokedex.py`: CLI. Carga datos base (1-100 Kanto), permite buscar por numero, agregar, listar y exportar a `pokedex.txt`.
- `src/models/pokemon.py`: Clase `Pokemon` con numero, nombre, tipos y region.
- `src/models/pokedex.py`: Clase `Pokedex` con agregar, buscar, listar_ids y exportar_txt.

## Ejecutar

Desde la raiz del repo:

```powershell
python .\src\pokedex.py
```

Menu:

1. Buscar por numero
2. Agregar nuevo (numero, nombre, tipos separados por coma, region, habilidades separadas por coma). Si das menos de 2 habilidades se rellenan para que siempre haya 2.
3. Listar todos (tabla con tabulate)
4. Exportar a `pokedex.txt` (tabla markdown con tabulate)
5. Salir

## Datos

- `BASE_DATA` en `src/pokedex.py` trae los primeros 100 de Kanto (nombre y tipos en espanol). Las habilidades se cargan desde la tabla `ABILITIES` y cada Pokemon siempre muestra 2.

## Como ampliar

- Edita `BASE_DATA` para meter mas fijos.
- Usa la opcion 2 del menu para agregar en tiempo de ejecucion.
- Usa la opcion 4 para escribir `pokedex.txt`.

## Notas

- Sin dependencias externas.
- Pokedex simple para practicar.
