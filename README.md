# clima-cdmx

Script Python que consulta la API pública de [Open-Meteo](https://open-meteo.com/) y muestra el clima actual de Ciudad de México en la terminal.

## Características

- Temperatura actual (°C)
- Humedad relativa (%)
- Descripción de las condiciones meteorológicas en español
- Sin dependencias externas — solo stdlib de Python (`urllib`, `json`)

## Uso

```bash
python clima_cdmx.py
```

### Salida de ejemplo

```
========================================
   Clima actual — Ciudad de México
========================================
  Hora:        2026-05-21T18:15
  Temperatura: 18.1 °C
  Humedad:     68 %
  Condición:   Llovizna ligera
========================================
```

## Requisitos

- Python 3.6+
- Conexión a internet

## API

Datos provistos por [Open-Meteo](https://open-meteo.com/) — gratuita, sin API key requerida.  
Coordenadas utilizadas: `19.4326° N, 99.1332° O` (Ciudad de México).
