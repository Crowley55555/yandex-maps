import os

from geocoder import dgis_geocoder

DGIS_KEY = os.environ.get("DGIS_API_KEY")
if not DGIS_KEY:
    raise SystemExit("Задайте переменную окружения DGIS_API_KEY (пример — в .env.example)")

result = dgis_geocoder({
    "api_key": DGIS_KEY,
    "address": "Новосибирск, Красный проспект 1"
})
print(result)

result_1 = dgis_geocoder({
    "api_key": DGIS_KEY,
    "lat": 55.029876,
    "lon": 82.918543
})

print(result_1)
