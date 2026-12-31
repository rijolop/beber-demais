# Menudo pedo · Nochevieja

Juego de navegador en un solo archivo (`index.html`), sin compilación.

- **Jugar:** doce tragos virtuales antes de medianoche sin caerte. `Espacio` bebe, `←` `→` equilibran.
- **Mapa GPS:** vista aérea a pantalla completa con tu posición, la calle en la que estás resaltada y los bares cercanos. Al pararte 5 segundos junto a uno puedes brindar (virtualmente).

## Probar en local

```sh
python3 -m http.server 8000
```

Abre `http://localhost:8000`. El GPS solo funciona en `localhost` o con HTTPS.

## Datos abiertos

| Qué | Fuente | Licencia |
| --- | --- | --- |
| Foto aérea (solo España) y nombres de calle | [IGN / PNOA](https://pnoa.ign.es), scne.es | CC BY 4.0 |
| Callejero, bares y calles | [OpenStreetMap](https://www.openstreetmap.org/copyright), vía Overpass | ODbL |

No hace falta ninguna clave. Fuera de España se usa el callejero de OpenStreetMap.

La ubicación no se guarda. A Overpass se envía redondeada a unos 100 m; los servidores de mapas pueden deducir la zona por las imágenes que se piden.
