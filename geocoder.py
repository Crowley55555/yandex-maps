def dgis_geocoder(arguments):
    import requests

    api_key = arguments.get('api_key')
    address = arguments.get('address')
    lat = arguments.get('lat')
    lon = arguments.get('lon')
    country_code = arguments.get('country_code')

    if not api_key:
        return {"error": "Не указан обязательный параметр: api_key"}

    has_address = address is not None and address != ""
    has_coords = lat is not None and lon is not None

    if has_address and has_coords:
        return {"error": "Укажите либо 'address', либо обе координаты ('lat' и 'lon'), но не вместе."}
    if not has_address and not has_coords:
        return {"error": "Необходимо указать либо 'address', либо обе координаты ('lat' и 'lon')."}

    url = "https://catalog.api.2gis.com/3.0/geo/search"
    params = {
        'key': api_key,
        'lang': 'ru'
    }

    if country_code:
        params['country_code'] = country_code

    try:
        if has_address:
            params['q'] = address
        else:
            params['point'] = f"{lon},{lat}"

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

    except Exception as e:
        return {"error": f"Ошибка запроса: {str(e)}"}

    try:
        meta = data.get('meta', {})
        if meta.get('code') != 200:
            error_msg = data.get('error_msg', 'Неизвестная ошибка')
            return {"error": f"API ошибка {meta.get('code')}: {error_msg}"}

        items = data.get('result', {}).get('items', [])
        if not items:
            return {"error": "Ничего не найдено."}

        item = items[0]
        full_address = item.get('full_name', '').strip()

        if has_address:
            # Берём координаты из результата
            lon_res = item['point']['lon']
            lat_res = item['point']['lat']
        else:
            # Используем входные координаты
            lon_res = lon
            lat_res = lat

        return {
            "address": full_address,
            "latitude": float(lat_res),
            "longitude": float(lon_res)
        }

    except (KeyError, ValueError, TypeError, IndexError) as e:
        return {"error": f"Ошибка обработки ответа: {str(e)}. Ответ: {data}"}