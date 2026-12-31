# Pravděpodobnosti strategií (2026-12-31)

Po nákladech 0.15 % na stranu. P(T1) = cena došla na T1 dřív než na stop.

## donchian_1d (donchian_breakout, 1d)

Celkem 635 obchodů: P(T1) 32%, P(zisk) 51%, P(≥2R) 16%, Ø +0.39 R ± 0.12

Kalibrace na posledních 30 % (n=171): předpověď P(T1) 32% → skutečnost 29%; Ø R předpověď +0.44 → skutečnost +0.18; Brier 0.2126 (bez modelu 0.2069)

| Předpověď P(T1) | Obchodů | Ø předpověď | Skutečnost |
|---|---|---|---|
| 0%–35% | 156 | 31% | 29% |
| 45%–55% | 15 | 51% | 33% |

| Režim (trend · volatilita · objem) | n | P(T1) | P(zisk) | Ø R |
|---|---|---|---|---|
| with · low · normal | 160 | 31% | 51% | +0.36 |
| with · mid · normal | 85 | 25% | 45% | +0.20 |
| neutral · mid · normal | 63 | 29% | 60% | +0.46 |
| with · low · high | 62 | 47% | 60% | +0.89 |
| with · mid · high | 56 | 32% | 45% | +0.21 |
| neutral · low · high | 54 | 37% | 54% | +0.40 |
| neutral · mid · high | 41 | 34% | 51% | +0.33 |
| neutral · low · normal | 32 | 41% | 53% | +0.75 |

## pullback_1d (pullback, 1d)

Celkem 656 obchodů: P(T1) 28%, P(zisk) 44%, P(≥2R) 16%, Ø +0.31 R ± 0.14

Kalibrace na posledních 30 % (n=224): předpověď P(T1) 30% → skutečnost 26%; Ø R předpověď +0.34 → skutečnost +0.15; Brier 0.1947 (bez modelu 0.1919)

| Předpověď P(T1) | Obchodů | Ø předpověď | Skutečnost |
|---|---|---|---|
| 0%–35% | 224 | 30% | 26% |

| Režim (trend · volatilita · objem) | n | P(T1) | P(zisk) | Ø R |
|---|---|---|---|---|
| with · low · normal | 290 | 31% | 45% | +0.37 |
| with · mid · normal | 212 | 28% | 43% | +0.23 |
| with · high · normal | 74 | 22% | 34% | -0.02 |
| with · low · high | 33 | 21% | 52% | +0.28 |
| with · mid · high | 32 | 31% | 50% | +0.94 |

