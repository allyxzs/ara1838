<p align="center"><img src="assets/demo.gif" alt="ARA 1838 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1838 logo" width="120"></p>

# ARA 1838 — Business Trip Planner

**Agenda, recibos e diária em uma maleta — chegue preparado e preste contas sem dor.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1838/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1838 planeja a viagem de trabalho de ponta a ponta: total de diárias, recibos por categoria, o que é reembolsável e o que falta recibo, conflitos de agenda e orçamento restante — com pontuação de prontidão.

- Interface escura premium única, com metáfora, paleta e layout próprios
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código
- Zero dependências — só biblioteca padrão

## Interface

![ARA 1838](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1838 demo
./bin/ara1838 plan exemplo/trip.json
./bin/ara1838 grafico assets/grafico.svg
./bin/ara1838 serve   # http://127.0.0.1:18380
make check
```

## Demo determinística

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

## Entrada de exemplo

[`exemplo/trip.json`](exemplo/trip.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1838","porta":18380}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/analyze` | analyze the JSON payload of `exemplo/trip.json` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

Este é um planejador local sobre dados que você digita. Ele **não** reserva viagens, não envia relatórios de despesas e não substitui a política de viagens do seu empregador, regras fiscais ou orientação contábil; diárias e orçamento devem ser confirmados por você.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
