# ara1962 · Korean Banchan Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Cuencos pequeños, mesa grande: planificador de kimchi y banchan para la mesa coreana.**

## Qué hace

Planifica un lote de kimchi de col (sal, salmuera, gochugaru, ajo, jengibre, salsa de pescado, pasta de harina de arroz) con ventana de fermentación a temperatura ambiente según la temperatura, además de cuánto banchan y arroz poner en la mesa para tus personas y número de acompañamientos.

La interfaz web es totalmente trilingüe (inglés por defecto, portugués y español en el selector, preferencia guardada en localStorage).

## Demo (determinista, sin conexión)

```bash
./bin/ara1962 demo
./bin/ara1962 banchan exemplo/banchan.json
```

```json
{
  "cabbage_kg": 2.0,
  "salt_g": 50.0,
  "brine_water_ml": 1000.0,
  "gochugaru_g": 120.0,
  "garlic_g": 60.0,
  "ginger_g": 20.0,
  "fish_sauce_ml": 80.0,
  "rice_flour_g": 30.0,
  "sugar_g": 24.0,
  "room_window_days": 2,
  "banchan_total_g": 1200.0,
  "rice_dry_g": 360.0,
  "warnings": [
    "long_room",
    "food_safety"
  ]
}
```

![Captura de la interfaz](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1962 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1962 serve        # http://127.0.0.1:19620
./bin/ara1962 --version
make check
```

## API

API JSON local en el mismo puerto (`127.0.0.1:19620`):

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI (EN/PT/ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1962","porta":19620}` |
| `GET /api/demo` | Deterministic demo result |
| `POST /api/banchan` | Main command with a JSON body like `exemplo/banchan.json` |

## Pruebas

Comprobación completa (pruebas, diff del gráfico, demo y comando de ejemplo) en una copia limpia:

```bash
make check
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1`, sin telemetría, sin CDN y sin llamadas de red externas. Cero dependencias — solo biblioteca estándar.

## Límites honestos

Límites honestos y seguridad alimentaria: mantén todo limpio, el kimchi sumergido, refrigera tras la ventana a temperatura ambiente y descarta cualquier lote con moho, viscosidad u olores extraños. Ante la duda, tíralo; este planificador no sustituye la guía oficial de seguridad alimentaria.

## Licencia

MIT — ver [LICENSE](LICENSE).
