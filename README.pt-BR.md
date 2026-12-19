# ara1962 · Korean Banchan Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Tigelas pequenas, mesa grande: planejador de kimchi e banchan para a mesa coreana.**

## O que faz

Planeja um lote de kimchi de acelga (sal, salmoura, gochugaru, alho, gengibre, molho de peixe, pasta de farinha de arroz) com janela de fermentação em temperatura ambiente conforme a temperatura, além de quanto banchan e arroz pôr na mesa para as suas pessoas e número de acompanhamentos.

A interface web é totalmente trilíngue (inglês padrão, português e espanhol no seletor, preferência salva em localStorage).

## Demo (determinística, offline)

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

![Print da interface](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1962 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1962 serve        # http://127.0.0.1:19620
./bin/ara1962 --version
make check
```

## API

API JSON local na mesma porta (`127.0.0.1:19620`):

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI (EN/PT/ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1962","porta":19620}` |
| `GET /api/demo` | Deterministic demo result |
| `POST /api/banchan` | Main command with a JSON body like `exemplo/banchan.json` |

## Testes

Checagem completa (testes, diff do gráfico, demo e comando de exemplo) numa cópia limpa:

```bash
make check
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1`, sem telemetria, sem CDN e sem chamadas de rede externas. Zero dependências — só biblioteca padrão.

## Limites honestos

Limites honestos e segurança alimentar: mantenha tudo limpo, o kimchi submerso, refrigere após a janela em temperatura ambiente e descarte qualquer lote com mofo, viscosidade ou cheiro estranho. Na dúvida, jogue fora; este planejador não substitui orientações oficiais de segurança alimentar.

## Licença

MIT — veja [LICENSE](LICENSE).
