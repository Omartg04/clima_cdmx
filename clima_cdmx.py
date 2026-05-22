import json
import urllib.parse
import urllib.request

WMO_DESCRIPTIONS = {
    0: "Cielo despejado",
    1: "Principalmente despejado",
    2: "Parcialmente nublado",
    3: "Nublado",
    45: "Niebla",
    48: "Niebla con escarcha",
    51: "Llovizna ligera",
    53: "Llovizna moderada",
    55: "Llovizna intensa",
    61: "Lluvia ligera",
    63: "Lluvia moderada",
    65: "Lluvia intensa",
    71: "Nevada ligera",
    73: "Nevada moderada",
    75: "Nevada intensa",
    77: "Granizo fino",
    80: "Chubascos ligeros",
    81: "Chubascos moderados",
    82: "Chubascos intensos",
    85: "Chubascos de nieve ligeros",
    86: "Chubascos de nieve intensos",
    95: "Tormenta eléctrica",
    96: "Tormenta con granizo ligero",
    99: "Tormenta con granizo intenso",
}


def obtener_clima():
    params = urllib.parse.urlencode({
        "latitude": 19.4326,
        "longitude": -99.1332,
        "current": "temperature_2m,relative_humidity_2m,weather_code",
        "timezone": "America/Mexico_City",
    })
    url = f"https://api.open-meteo.com/v1/forecast?{params}"

    with urllib.request.urlopen(url, timeout=10) as response:
        datos = json.loads(response.read().decode())

    actual = datos["current"]
    temperatura = actual["temperature_2m"]
    humedad = actual["relative_humidity_2m"]
    codigo = actual["weather_code"]
    descripcion = WMO_DESCRIPTIONS.get(codigo, f"Código desconocido ({codigo})")
    hora = actual["time"]

    print("=" * 40)
    print("   Clima actual — Ciudad de México")
    print("=" * 40)
    print(f"  Hora:        {hora}")
    print(f"  Temperatura: {temperatura} °C")
    print(f"  Humedad:     {humedad} %")
    print(f"  Condición:   {descripcion}")
    print("=" * 40)


if __name__ == "__main__":
    obtener_clima()
