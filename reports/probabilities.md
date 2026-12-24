# Pravděpodobnosti strategií (2026-12-24)

Po nákladech 0.15 % na stranu. P(T1) = cena došla na T1 dřív než na stop.

## donchian_1d (donchian_breakout, 1d)

Celkem 635 obchodů: P(T1) 32%, P(zisk) 51%, P(≥2R) 16%, Ø +0.40 R ± 0.12

Kalibrace na posledních 30 % (n=171): předpověď P(T1) 33% → skutečnost 29%; Ø R předpověď +0.45 → skutečnost +0.18; Brier 0.2126 (bez modelu 0.2069)

| Předpověď P(T1) | Obchodů | Ø předpověď | Skutečnost |
|---|---|---|---|
| 0%–35% | 156 | 31% | 29% |
| 45%–55% | 15 | 51% | 33% |

| Režim (trend · volatilita · objem) | n | P(T1) | P(zisk) | Ø R |
|---|---|---|---|---|
| with · low · normal | 160 | 31% | 51% | +0.36 |
| with · mid · normal | 85 | 25% | 45% | +0.20 |
| neutral · mid · normal | 62 | 29% | 61% | +0.49 |
| with · low · high | 62 | 47% | 60% | +0.89 |
| with · mid · high | 56 | 32% | 45% | +0.21 |
| neutral · low · high | 54 | 37% | 54% | +0.40 |
| neutral · mid · high | 41 | 34% | 51% | +0.33 |
| neutral · low · normal | 33 | 42% | 55% | +0.76 |

## pullback_1d (pullback, 1d)

Celkem 653 obchodů: P(T1) 28%, P(zisk) 44%, P(≥2R) 16%, Ø +0.31 R ± 0.14

Kalibrace na posledních 30 % (n=222): předpověď P(T1) 30% → skutečnost 26%; Ø R předpověď +0.34 → skutečnost +0.16; Brier 0.1958 (bez modelu 0.193)

| Předpověď P(T1) | Obchodů | Ø předpověď | Skutečnost |
|---|---|---|---|
| 0%–35% | 222 | 30% | 26% |

| Režim (trend · volatilita · objem) | n | P(T1) | P(zisk) | Ø R |
|---|---|---|---|---|
| with · low · normal | 290 | 31% | 45% | +0.37 |
| with · mid · normal | 211 | 28% | 43% | +0.23 |
| with · high · normal | 73 | 22% | 34% | -0.00 |
| with · low · high | 33 | 21% | 52% | +0.28 |
| with · mid · high | 31 | 32% | 52% | +1.00 |

