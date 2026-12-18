<p align="center"><img src="assets/demo.gif" alt="ARA 1838 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1838 logo" width="120"></p>

# ARA 1838 — Business Trip Planner

**Agenda, recibos y dietas en un maletín — llega preparado y rinde gastos sin dolor.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1838/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1838 planifica el viaje de trabajo de principio a fin: total de dietas, recibos por categoría, qué es reembolsable y qué falta recibo, conflictos de agenda y presupuesto restante — con puntuación de preparación.

- Interfaz oscura premium única, con metáfora, paleta y diseño propios
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo sin conexión determinista, gráfico SVG del propio código
- Cero dependencias — solo biblioteca estándar

## Interfaz

![ARA 1838](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1838 demo
./bin/ara1838 plan exemplo/trip.json
./bin/ara1838 grafico assets/grafico.svg
./bin/ara1838 serve   # http://127.0.0.1:18380
make check
```

## Demo determinista

```text
ARA 1838 — Business Trip Planner (demo, 2026-12-18)
- Receipt · Hotel (hotel) · 620.00 · receipt ok
- Receipt · Meals (meals) · 210.00 · receipt ok
- Receipt · Transport (transport) · 145.00 · receipt ok
- Receipt · Incidentals (other) · 38.00 · NO RECEIPT
- Day 1 09:00 · Client kickoff (meeting)
- Day 1 09:00 · Vendor call (call)
- Day 1 14:00 · Site tour (visit)
- Day 2 10:00 · Workshop (meeting)
- Day 3 11:00 · Negotiation (meeting)
- Day 4 16:00 · Flight home (travel)
score 70 · per-diem 720.00 · receipts 1013.00 (reimbursable 975.00, missing 38.00) · conflicts 1 · budget remaining 267.00
```

## Entrada de ejemplo

[`exemplo/trip.json`](exemplo/trip.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1838","porta":18380}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/analyze` | analyze the JSON payload of `exemplo/trip.json` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con preferencia guardada en `localStorage`.

## Límites honestos

Este es un planificador local sobre datos que tú escribes. **No** reserva viajes, no envía informes de gastos y no reemplaza la política de viajes de tu empleador, las normas fiscales ni el asesoramiento contable; las dietas y el presupuesto debes confirmarlos tú.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
