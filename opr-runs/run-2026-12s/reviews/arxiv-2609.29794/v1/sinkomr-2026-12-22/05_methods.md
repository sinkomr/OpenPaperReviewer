# Phase 5: Methods deep-dive

## Curie–Weiss averaging and crystal-field estimate (P-13, P-14)

**What was done.** Weiss temperatures from fits to the inverse of the mean susceptibility (θavg) and to each direction (θa, θb, θc); B20 and B22 from Eqs. A.2 with θp = θavg.

**Finding (calculation).** Summing Eqs. A.2 gives θp = (θa+θb+θc)/3. θavg does not equal this mean, so the three routes disagree. Using the mean:

| R | θavg (K) | mean θi (K) | B20 (meV) | B22 (meV) |
|---|---|---|---|---|
| Tb | −43.8 | −51.3 | 0.119 | 0.114 |
| Dy | −23.4 | −29.9 | 0.077 | 0.083 |
| Ho | −8.9 | −10.3 | 0.018 | 0.038 |
| Er | −7.6 | −4.3 | −0.018 | −0.013 |
| Tm | −2.0 | −5.1 | −0.086 | −0.080 |

(Er uses θb = +6 K, the value Fig. A.14 was evidently computed with; Fig. 13d prints −6.0.) Signs are unchanged from the paper's main conclusion.

The de Gennes comparison of θ depends on the same choice (D-04). Captions of Figs. 5–10 describe a third definition (mean of inverses) that the plotted curve does not follow (D-09).

## dHvA analysis (P-6, P-15)

Third-order polynomial background and FFT over 4.3–5.5 T: adequate for identifying one frequency per orientation; resolution about 1/Δ(1/B) ≈ 20 T. No temperature or Dingle analysis, so mass and mobility are qualitative. Onsager areas are misprinted by a factor of 10 (B-04).

## Specific heat and entropy (P-16)

LuAlGe subtraction and spline to the origin; the paper itself states the limits for Gd, Er and Tm and treats entropies as qualitative or lower bounds. This is appropriate.

## Structure and transport (P-3, P-12)

Single-crystal refinement exists for HoAlGe only. The number of crystals per measurement and the geometry-factor uncertainty of ρ are not stated. HoAlGe current direction is given as I∥b (Fig. 8b) and I∥c (Fig. 8f).

## DFT (P-17)

PBE with PAW; structure source and relaxation not stated; Wilson loops shown on two planes; no parity analysis.

## Availability (P-1)

Data "will be made available" at a DataShare DOI; the DOI could not be checked. No code statement.
