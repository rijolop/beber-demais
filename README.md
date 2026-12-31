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
| Callejero, bares y calles | [OpenStreetMap](https://www.openstreetmap.org/copyright), vía Overpass | ODbL |

No hace falta ninguna clave. Fuera de España se usa el callejero de OpenStreetMap.

La ubicación no se guarda. A Overpass se envía redondeada a unos 100 m; los servidores de mapas pueden deducir la zona por las imágenes que se piden.
