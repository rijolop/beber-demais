# Beber Demais · Ruta de Nochevieja

Juego de navegador en un solo archivo (`index.html`), sin compilación.

- **Mapa real:** vista aérea o callejero con los bares cercanos. Con el GPS activado ves tu posición y la calle en la que estás, resaltada. Párate junto a un bar y acierta la copa en movimiento.
- **Práctica:** ruta con seis bares ficticios, sin GPS.

Todos los tragos son virtuales.

## Probar en local

```sh
python3 -m http.server 8000
```

Abre `http://localhost:8000`. El GPS solo funciona en `localhost` o con HTTPS.

## Datos abiertos

| Qué | Fuente | Licencia |
| --- | --- | --- |
| Foto aérea (solo España) y nombres de calle | [IGN / PNOA](https://pnoa.ign.es), scne.es | CC BY 4.0 |
| Bares de España (`data/bares`) | [Overture Maps](https://overturemaps.org) (Meta, Microsoft, Foursquare y otros) | CDLA Permissive 2.0, Apache 2.0 y CC0 |
| Callejero, bares y calles | [OpenStreetMap](https://www.openstreetmap.org/copyright), vía Overpass | ODbL |

No hace falta ninguna clave. Fuera de España se usa el callejero de OpenStreetMap.

La ubicación no se guarda. A Overpass se envía redondeada a unos 100 m; los servidores de mapas pueden deducir la zona por las imágenes que se piden.

### Actualizar los bares

Overture publica una versión nueva cada mes. Para regenerar `data/bares` con la última:

```sh
pip install duckdb
python tools/bares.py
```

El juego combina esos bares con los de OpenStreetMap y quita los repetidos por nombre y cercanía.

## Vista 3D

MapLibre GL JS y el estilo Liberty de [OpenFreeMap](https://openfreemap.org/) representan los edificios con datos de OpenMapTiles y OpenStreetMap. Las alturas pueden ser estimadas. Arrastra con dos dedos para cambiar la inclinación y gira para orientar la cámara. Toca «Volver a 2D» para usar la fotografía aérea o el callejero. Si no hay WebGL, se conserva la vista 2D. La carga de los mapas revela la zona visible a sus proveedores.

La acción de GitHub Pages publica `index.html` y `data/` cuando cambia main.
