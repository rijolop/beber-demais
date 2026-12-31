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

## Comprobación local en Carballo (A Coruña)

Para los puntos sin nombre se contrastó la dirección de la parcela del [Catastro](https://www.sedecatastro.gob.es/) con las fichas de Páxinas Galegas. La dirección por sí sola no acredita que el negocio siga abierto.

| Punto OSM | Dirección | Ficha coincidente |
| --- | --- | --- |
| [5152420247](https://osm.org/node/5152420247) | Eduardo Pondal, 9 | [Cafetería Mar](https://www.paxinasgalegas.es/mar-623654em.html) |
| [14039841660](https://osm.org/node/14039841660) | Fomento, 18 | [Bar Cafetería Tempo](https://www.paxinasgalegas.es/tempo-731327em.html) |
| [14532547713](https://osm.org/node/14532547713) | Río Anllóns, 14 | [Mesón Lar A Anduriña](https://www.paxinasgalegas.es/lar-a-anduri%C3%B1a-719279em.html) |
| [5149769248](https://osm.org/node/5149769248) | Hórreo, 2 | Oito Bar (Overture Maps) |
| [5157705424](https://osm.org/node/5157705424) | Colón, 6 | Café Colón (Overture Maps) |

Los nombres de OpenStreetMap y los alias personales tienen prioridad sobre estas referencias. Si el punto cambia de posición 8 m o más se descarta la referencia local.
