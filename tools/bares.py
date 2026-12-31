"""Genera data/bares/*.json con los bares de España a partir de Overture Maps.

Uso: pip install duckdb && python tools/bares.py
Cada archivo cubre una celda de 0,1° y contiene filas [id, nombre, latitud, longitud].
"""
import collections, json, math, os, pathlib, re, shutil, sys, urllib.request
import duckdb

BUCKET = 'https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com/'
OUT = pathlib.Path(__file__).parent.parent / 'data' / 'bares'
ZONES = [(-9.4, 4.4, 35.1, 43.9), (-18.2, -13.3, 27.6, 29.5)]  # península, Baleares, Ceuta y Melilla; Canarias
TYPES = ('bar pub cocktail_bar beer_bar wine_bar tapas_bar sports_bar gastropub irish_pub gay_bar hookah_bar '
         'piano_bar dive_bar hotel_bar beach_bar bar_tabac speakeasy lounge dance_club salsa_club brewery '
         'cafe coffee_shop cafeteria bar_and_grill_restaurant').split()
# Restaurantes y similares que por su nombre son bares
NAME = (r'(?i)\b(bar|gastrobar|caf[eé]|cafeter[ií]a|cafetar[ií]a|tabern\w*|cervecer\w*|cervexer\w*|cervexar\w*|mes[oó]n|tasca|'
        r'bodeg[oó]n|bodega|tapas?|taper[ií]a|pub|vinoteca|vermuter\w*|sidrer\w*|furancho|cantina|chiringuito|\w*xamoner\w*|jamoner\w*)')
NOT_FOOD = 'winery candy_store warehouse_club_store internet_cafe dog_cafe'.split()
MIN_CONFIDENCE = 0.4


def listing(query):
    return urllib.request.urlopen(BUCKET + '?list-type=2&' + query).read().decode()


def main():
    release = max(re.findall(r'release/[\d.-]+/', listing('prefix=release/&delimiter=/')))
    keys = re.findall(r'<Key>([^<]+\.parquet)</Key>', listing(f'prefix={release}theme=places/type=place/'))
    print(release, len(keys), 'archivos')
    db = duckdb.connect()
    db.execute('install httpfs; load httpfs')
    if os.environ.get('SSL_CERT_FILE'):
        db.execute(f"set ca_cert_file='{os.environ['SSL_CERT_FILE']}'")
    if os.environ.get('HTTPS_PROXY'):
        db.execute(f"set http_proxy='{os.environ['HTTPS_PROXY']}'")
    where = ' or '.join(f'(bbox.xmin between {a} and {b} and bbox.ymin between {c} and {d})' for a, b, c, d in ZONES)
    rows = db.execute(f"""
        select id, names.primary, bbox.ymin, bbox.xmin from read_parquet({[BUCKET + k for k in keys]!r})
        where ({where}) and addresses[1].country = 'ES' and names.primary is not null
          and operating_status is distinct from 'permanently_closed' and confidence >= {MIN_CONFIDENCE}
          and (list_contains({TYPES!r}, taxonomy.primary)
               or list_contains(taxonomy.hierarchy, 'food_and_drink') and not list_contains({NOT_FOOD!r}, taxonomy.primary)
                  and regexp_matches(names.primary, $1))
        order by id""", [NAME]).fetchall()
    if len(rows) < 50000:
        sys.exit(f'Solo {len(rows)} bares: algo ha fallado, no se toca nada')
    cells = collections.defaultdict(list)
    for id, name, lat, lon in rows:
        cells[math.floor(lat * 10), math.floor(lon * 10)].append([id.replace('-', '')[:12], ' '.join(name.split())[:70], round(lat, 5), round(lon, 5)])
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    for (lat, lon), bars in cells.items():
        (OUT / f'{lat}_{lon}.json').write_text(json.dumps(bars, ensure_ascii=False, separators=(',', ':')))
    print(len(rows), 'bares en', len(cells), 'celdas')


main()
