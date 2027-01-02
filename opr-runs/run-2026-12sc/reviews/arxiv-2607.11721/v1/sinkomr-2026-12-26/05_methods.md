# Phase 5: methods

## Topic 1: transport measurement and device range

**What the paper does.** 100 mK, two-probe lock-in with a 3447 Ω series resistance subtracted, slow field sweeps with training (p. 19). Four moiré devices and one control.

**What standard practice requires.** Zero-resistance criterion stated, raw maps shown [C-001].

**Assessment.** Sound: raw dV/dI maps and repeated field scans are shown. Gap: colour maps with a 0 to 5 kΩ scale cannot show zero against a few hundred ohms, and only GH1 and GH2 carry the high-field result.

**Claims affected.** A-01, C-01, C-11.

**What would close it.** Zero-bias line cuts against B up to 6 T for both devices.

## Topic 2: what counts as superconducting at high field

**What the paper does.** Uses dV/dI traces at chosen points (Fig. 2b) and 1/R maps as proxy, with a maximum-field line (Fig. 3d,e) whose extraction is not described.

**What standard practice requires.** Interference or zero resistance at the field claimed [C-001, C-002].

**Assessment.** Gap: interference stops at 4.5 T, zero-bias resistance is finite at 5.7 T.

**Claims affected.** C-01, C-02, E-03.

**What would close it.** A stated threshold, and interference maps near 6 T.

## Topic 3: ballisticity and length regime

**What the paper does.** Fabry-Pérot analysis with stated smoothing and polynomial background; I_c(T) exponential fits; I_cR_N against L.

**What standard practice requires.** δE ∝ 1/L in the long limit, suppressed values when L is comparable to ξ [C-004].

**Assessment.** Fabry-Pérot sound. Gap in the δE analysis: large intercept, implied v_F from 0.6 to 1.13×10⁶ m/s.

**Claims affected.** A-04, A-06, A-07.

**What would close it.** A finite-ξ fit to all devices.

## Topic 4: locating the high-field current

**What the paper does.** Zero-field Dynes-Fulton inversion; 200 nA normal-state maps; a non-aligned control.

**What standard practice requires.** A probe of bulk against edge at the fields of interest [C-001].

**Assessment.** The control and the 200 nA maps are useful. Gap: nothing locates the current at high field.

**Claims affected.** C-08, D-06.

**What would close it.** Width dependence or interference analysis at high field.

## Topic 5: calculation and comparison with data

**What the paper does.** Continuum model, 100 Landau levels, 205 fluxes, ⟨v²⟩ averaged in a 0.1 meV window (SI I).

**What standard practice requires.** Mean-square velocity as a normal-state conductivity proxy [C-008]; a quantitative measure for a theory-experiment match.

**Assessment.** The band calculation is documented. Gaps: threshold inconsistent with the stated v_F; comparison by eye; linecuts at p = 4 to 6, where velocities are small and sensitive to the window; Fig. 3 caption says one valley, SI Eq. (55) two.

**Claims affected.** D-03, D-05, D-06.

**What would close it.** A correlation against null models, and a consistent threshold.

## Topic 6: uncertainties and recomputed numbers

**What the paper does.** Gives uncertainties on θ, ΔB, I_c, v_F.

**What standard practice requires.** Propagation into derived values.

**Assessment.** Mostly present for measured values. Recomputed and agreeing: ΔB (2.12 mT), 2r_c = L curve, flux-to-field conversions, 205 fluxes, I_c at 2.5 T. Not agreeing: 0.42 v_F (0.53), 0.01 nA (envelope 0.16 nA), v_F from δE. Also p. 20: ±6×10¹² cm⁻² is n/n_s ≈ ±2.4 at n_s = 2.5×10¹² cm⁻², not ±2.7.

**Claims affected.** C-06, D-03, A-07.

**What would close it.** Correcting these numbers.

## Topic 7: availability

**What the paper does.** Data on reasonable request; no code.

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** A repository with the maps behind Figs. 2 and 3 and the band code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | Topic 6 |
| P-3 | Control for high-field effect | complies | C-12 |
| P-4 | Alternatives to mechanism | departs | C-08, D-06 |
| P-5 | Processing described and robust | not enough detail to tell | Topic 3; D-05 |
| P-6 | Evidence proportionate to tier 3 | departs | C-02, D-06 |
| P-7 | Conclusions match results | departs | C-02, E-03 |
| P-8 | Numbers recompute | departs | Topic 6 |
| P-9 | Device count | complies | A-01 |
| P-10 | Zero resistance shown | departs | C-01, C-11 |
| P-11 | Interference at claimed field | departs | C-02 |
| P-12 | Bulk against edge | departs | Topic 4 |
| P-13 | Long-junction analysis valid | departs | A-06 |
| P-14 | Velocity proxy as in source | departs | D-05 |
| P-15 | Quantitative comparison | departs | D-05 |

## Effect on verdicts

No verdict changed. Phase 7 lowered the severity of A-06 and D-03 to Minor (07_verification.md).
