from geocoder import dgis_geocoder
result = dgis_geocoder({
    "api_key": "7265dcf5-2d72-4453-be30-d6a9bd16937f",
    "address": "Новосибирск, Красный проспект 1"
})
print(result)

result_1 = dgis_geocoder({
    "api_key": "ваш_реальный_api_ключ_от_2gis",
    "lat": 55.029876,
    "lon": 82.918543
})

print(result_1)