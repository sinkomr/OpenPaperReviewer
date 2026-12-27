# Phase 5: Methods deep-dive

## Topic 1: Oxygen supply and its bounds

**What the paper does.** O₂ is set and read by RGA before Ar, then Ar is admitted to 3.2×10⁻² Torr (Sec. II.A). Flux ratios are computed from the pre-Ar pressure.

**What standard practice requires.** Reactive species in the growth environment affect nucleation and grain growth [C-010], so their supply during deposition needs a bound.

**Assessment.** Sound: the flux arithmetic, the upper-bound argument for dosed O₂, the pre-exposure estimate, and a wide dose range with one fixed rate and power. Gap: process-gas and outgassing impurities are not bounded; the pre-shutter exposure differs between conditions and is not part of the map coordinate.

**Claims affected.** A-03, C-13, F-01.

**What would close it.** Ar purity and purification stated; process-pressure RGA; SIMS on selected films.

## Topic 2: Texture-coefficient analysis

**What the paper does.** Eq. 1 with N = 153, PowderCell reference for a 50:50 α/β mixture, thin-film absorption factor, ±25 % from the 220/110 pair (Sec. II.B).

**What standard practice requires.** Two orders of one pole family give the same coefficient within uncertainty (unverified judgement; texture coefficients go back to [C-011], record only).

**Assessment.** Sound: absorption correction and a common reference for both phases; the paper says the weights are not volume fractions and that rocking curves would be needed. Gap: a strongly textured film puts almost all of N on one to four lines, so ternary weights depend on weak-peak fits; the pair ratios in Fig. 4 (mean about 0.6) do not match the quoted 1.03 ± 0.25; no areas are tabulated.

**Claims affected.** C-02, C-03, C-07, C-08, C-10, E-01, E-06.

**What would close it.** A table of I, I₀, G and C for all 24 films.

## Topic 3: Agreement between figures, text and abstract

**What the paper does.** The same coefficients appear as bars (Fig. 4), heat maps (Fig. 5), a ternary map (Fig. 6), an Arrhenius plot (Fig. 8) and in the text.

**What standard practice requires.** One value per quantity (checklist C-CONSISTENCY).

**Assessment.** Gap. Fig. 4 disagrees with Figs 5, 6, 8 and the text for the 300 °C films at 2.5×10⁻⁹, 4×10⁻⁸ and 2.2×10⁻⁷ Torr, the 700 °C highest-dose film, and the 900 °C trace-dose film; Fig. 5 also disagrees with Fig. 4 in size at other tiles. The raw scans (Fig. 2) favour Fig. 4 where peaks can be judged by eye (β at 300 °C; (222) at 2.2×10⁻⁷ Torr), but a log plot cannot settle areas. Top axes of Figs 3, 5, 6, 7 are reversed.

**Claims affected.** C-02 to C-09, C-12, E-01, E-06.

**What would close it.** Regenerate every figure from one table of fit results.

## Topic 4: Line-profile analysis

**What the paper does.** Single-line Voigt separation, K = 0.95, corundum instrument function, ±20 nm and ±0.75×10⁻³ (Sec. II.B.3).

**What standard practice requires.** Single-line separation is model dependent; multiple orders are preferred where available (unverified judgement).

**Assessment.** Sound: instrument function measured; the paper says trends matter more than absolute values and states large uncertainties. Gap: (110)/(220) pairs are not used for a two-order check; breadths of near-absent peaks are reported without a flag; one ε value is quoted wrongly.

**Claims affected.** D-01 to D-03.

**What would close it.** Williamson–Hall on the pairs; fitted breadths with uncertainties.

## Topic 5: AFM grain analysis

**What the paper does.** Ellipse fits to segmented grains on two films (Sec. II.C, III.F).

**What standard practice requires.** A preferred direction is checked against scan rotation; in-plane variants are established by XRD φ scans (unverified judgement).

**Assessment.** Sound: inert-atmosphere imaging and a stated tip-convolution limit. Gap: no rotated scan, no φ scan, no statistics on the angle histograms; films imaged are not identified.

**Claims affected.** D-05 to D-08.

**What would close it.** φ scans; AFM at two scan angles.

## Topic 6: Sampling and replication

**What the paper does.** One film per condition, 24 films.

**What standard practice requires.** Independent repeats before calling a window reproducible.

**Assessment.** Gap: the non-monotonic orientation pattern cannot be told apart from run-to-run scatter.

**Claims affected.** C-09, C-14, C-15, E-01.

**What would close it.** Three repeats at the key conditions.

## Topic 7: Data availability

**What the paper does.** "available upon request".

**What standard practice requires.** Deposited data with an identifier.

**Assessment.** Gap: the conflicts in Topic 3 cannot be resolved by a reader.

**Claims affected.** All of group C.

**What would close it.** Deposit raw scans and fit tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Uncertainties follow from data | departs | C-10, E-01; Topic 2 |
| P-3 | Calibrations described | not enough detail to tell | A-01; RGA calibration not stated |
| P-4 | Impurity control | departs | A-03; Topic 1 |
| P-5 | Alternatives tested | departs | E-02, F-01 |
| P-6 | Processing described | complies | Topic 2 |
| P-7 | Conclusions match results | departs | C-14, C-15 |
| P-8 | Values agree everywhere | departs | Topic 3 |
| P-9 | Derived numbers recompute | complies | A-02, E-01, E-04, F-02; exceptions C-03, D-05 |
| P-10 | Replication stated | departs | Topic 6 |
| P-11 | Pole-family pairs consistent | departs | C-10 |
| P-12 | Size/strain cross-check | departs | D-01; Topic 4 |
| P-13 | Impurity flux at growth front | departs | A-03; Topic 1 |
| P-14 | AFM anisotropy artefacts | departs | D-06, D-07 |

## Effect on verdicts

No verdict changed.
