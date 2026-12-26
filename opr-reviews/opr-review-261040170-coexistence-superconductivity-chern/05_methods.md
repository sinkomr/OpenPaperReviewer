# Phase 5: Methods deep-dive

The Methods section is in the Supplementary Materials, which were not supplied, so this phase assesses what the main text and figures show. Where the answer is "not enough detail to tell", the information may be in the missing Methods.

## Topic 1: Transport evidence for superconductivity

**What the paper does.** One voltage-probe pair in D1 (Fig. 2): R(T) through the transition with Tc at 0.5 RN, dV/dI(Idc) at several T, dV/dI(Idc, B⊥), dV/dI(Idc, ν). Residual ≈20 Ω is stated (p. 3). D3 is said to reproduce the pocket (Fig. S11).

**What standard practice requires.** Zero resistance within a stated floor, more than one contact pair, excitation independence; bulk probes where possible (CL-SUPERCONDUCTIVITY 1, 5). In twisted graphene SC, the closest study [C-002] checked a second probe pair and four thermal cycles, and qualified the state as "incipient" because the resistance stays finite.

**Assessment.** Gap. The transition, Ic and B⊥c signatures are clear and consistent with each other. Zero resistance is not reached, only one probe pair is shown, and the excitation current is not stated. The data therefore establish a superconducting transition in part of the current path, not global superconductivity between the probes.

**Claims affected.** B-04, G-01, D-01 (the "SC" at 2 T is the same partially resistive state).

**What would close it.** Rxx(T) from every available probe pair at two excitation levels, the noise floor stated, and the residual given as a fraction of RN.

## Topic 2: Stacking order, twist angle and homogeneity

**What the paper does.** Stacking characterization and twist-angle determination are referred to Methods and Fig. S1. The text gives single angles (1.19°–1.35°) without uncertainties.

**What standard practice requires.** Stacking checked by Raman or IR imaging on the finished device; θ from the density of full-filling features, with spread across contact pairs (T-VAN-DER-WAALS 1–3).

**Assessment.** Not enough detail to tell for the direct characterization. Sound as far as can be checked: the ν = ±4 positions and the integer Streda Chern numbers (A-02, E-01 to E-03) are consistent with θ = 1.20° for D1. Twist homogeneity, which matters for the residual resistance and for the D1/D5 comparison, is not addressed.

**Claims affected.** A-01, A-02, A-07, B-04, F-02.

**What would close it.** θ from several contact pairs in D1 and D5 with uncertainties; Fig. S1.

## Topic 3: Low-temperature measurement conditions

**What the paper does.** Temperatures from 10 mK to 1.5 K are quoted. The thermometer, electron temperature, filtering, excitation and field alignment are not described in the main text. Fig. 4 has no stated temperature.

**What standard practice requires.** Thermometer and calibration, electron temperature in the same setup, filtered lines, and thermometry corrected for field (T-CRYOGENICS-THERMOMETRY 1, 3, 5, 6). For B// work, the misalignment and how it was corrected.

**Assessment.** Not enough detail to tell. For Tc ≈ 180 mK and TBKT ≈ 135 mK the difference between mixing-chamber and electron temperature can matter. RF heating could also contribute to a residual resistance or depress Ic.

**Claims affected.** B-02, B-06, D-01, D-03.

**What would close it.** A measurement-conditions paragraph: thermometry, electron temperature, filtering, excitation and frequency, and the alignment of B// to within a stated angle.

## Topic 4: Processing: symmetrization, background subtraction and Hall filling

**What the paper does.** ρxx/ρxy are symmetrized/antisymmetrized (Fig. 4, Fig. 3(g)–(i)). Oscillations in Fig. 3(e) are shown "after background subtraction". νH = (e n0 dRxy/dB⊥)⁻¹ is fitted in two B⊥ windows with standard-error bars. The conversion from R to ρ is not stated.

**What standard practice requires.** Each step described with parameters, with raw data shown alongside (C-PROCESSING 1, 2). For Hall data, a test of the single-carrier assumption (T-TRANSPORT 4).

**Assessment.** Sound for the Chern-insulator data: antisymmetrized hysteresis loops and Streda fans are standard and the conclusions do not depend on fine processing. Gap for the Fermiology: the background subtraction is unspecified. The single-carrier Hall filling is used in a regime where the paper itself reports electron and hole pockets, and the ±0.1 T window spans the SC-to-normal crossover.

**Claims affected.** C-04, C-08, C-11, F-06.

**What would close it.** The background model and window for Fig. 3(e); a two-carrier fit, or Hall filling from a window starting above B⊥c.

## Topic 5: Model fitting: GL coherence length and BKT

**What the paper does.** A linear GL fit to B⊥c(T) above 40 mK, with error bars from 0.45–0.55 RN thresholds; ξGL at three B// values. TBKT is read from a dashed dV/dI ∝ I² line on unlabelled curves.

**What standard practice requires.** Fit ranges and uncertainties from the fit, sensitivity to the range; for BKT, α(T) with TBKT where α = 3 (T-MODEL-FITTING 1, 6, 7; ad hoc P-64). [C-004] calls the same BKT fit "tentative".

**Assessment.** Gap. The threshold-based error bars are a reasonable robustness check (P-15), and the 2 T ξ value can be reproduced (D-03). Fit uncertainties are not given, the 0 and 1 T data are not shown, and the BKT analysis cannot be reproduced from the figure.

**Claims affected.** B-06, D-02, D-03, D-05.

**What would close it.** Show B⊥c(T) and fits at every B//, and α(T) for the BKT analysis, with uncertainties.

## Topic 6: Consistency between figures and between derived quantities

**What the paper does.** Quotes B⊥c on the "millitesla scale" from Fig. 2(e), ξGL = 467 nm at B// = 0 (Fig. 3(f)), Tc ≈ 180 mK at 0 T (Fig. 2(c)) and a 2 T GL fit reaching zero near 0.18 K (Fig. 3(f) inset).

**What standard practice requires.** One value per quantity, and figures whose conditions are stated (C-CONSISTENCY 1, 3).

**Assessment.** Gap. ξ = 467 nm implies B⊥c(0) ≈ 1.5 mT. If Fig. 2(e) is at B// = 0 inside the pocket, its low-resistance region extends beyond ±8 mT, which implies ξ ≲ 200 nm. The panel's B//, ν and D are not stated, so this may be a difference of conditions, but the reader cannot tell. Tc at 2 T ≈ Tc at 0 T, which the paper does not discuss and which bears on its "more tightly bound Cooper pairs" reading (D-05). Fig. 2(e) is also cited for B// dependence (D-02), which it cannot show on its own. Panels that are presented as separate measurements show different noise and detail; no duplicated data were seen (P-22).

**Claims affected.** B-08, D-02, D-03, D-05.

**What would close it.** State B//, ν and D for Fig. 2(e); give B⊥c(0) at each B// at one (ν, D).

## Topic 7: Chern-insulator characterization

**What the paper does.** For three states it shows ρxx/ρxy maps at ±0.2 T, Landau fans with Streda lines, and zero-field hysteresis loops (Fig. 4).

**What standard practice requires.** Zero-field quantization with vanishing ρxx, Streda slope, hysteresis, and the temperature, current and accuracy (CL-TOPOLOGICAL-INSULATORS 8; T-QUANTUM-TRANSPORT 2).

**Assessment.** Sound. Three independent signatures per state agree, and the Streda slopes recomputed with ns from θ = 1.20° give C ≈ 1.0, 2.9 and −3.0. Reporting gaps: no temperature, current or quantization accuracy; finite ρxx at (3, −3) not quantified; one contact configuration.

**Claims affected.** E-01, E-02, E-03 (verdicts unchanged).

**What would close it.** The measurement temperature and current, and the deviation of ρxy from h/Ce² with ρxx at the plateau centre.

## Topic 8: Replication, supplementary material and availability

**What the paper does.** Five devices are named. The SC is in D1, reproduced in D3 (S11). The CIs are in D1, reproduced in D3–D5 (asserted). The twist-angle comparison uses D1 versus D5 (S12). The Methods and all supplementary figures are referred to but not posted. Data are available "within the main text, figures and Supplementary Materials, or from the corresponding authors upon request"; code is available on request.

**What standard practice requires.** Yield and replication stated with data; data in a repository (C-AVAILABILITY; T-REPRODUCIBILITY 1, 3).

**Assessment.** Gap. Every replication and the whole twist-angle argument rest on material not available. Data and code are on request only, and the "Source data are provided with this paper" are not attached to the arXiv record.

**Claims affected.** A-04, B-10, C-02, C-06, C-09, D-07, E-04, F-02, F-04.

**What would close it.** Post the Supplementary Materials and the source data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or reproducible analysis | departs | Topic 8; A-05 |
| P-3 | Uncertainties stated | departs | B-02, B-06, D-03; Topic 5 |
| P-4 | Uncertainty propagated to ξ, νH | not enough detail to tell | D-03; Topic 5 |
| P-5 | Calibration of θ, field, density | not enough detail to tell | A-02; Topic 2, 3 |
| P-6 | Control comparison | complies | A-03 (D2 as 2+ABA control); B-01 (300 mK map) |
| P-7 | Blinding or pre-set analysis | not enough detail to tell | not stated; normal for this field |
| P-8 | Alternatives tested by measurement | departs | B-04, C-08, D-05 |
| P-9 | Tier-3 evidence strength | not applicable | no tier-3 claims |
| P-10 | Independent lines of evidence | complies | B-04 (R(T), Ic, B⊥c); E-01 to E-03 (maps, Streda, hysteresis) |
| P-11 | Conclusions match results | departs | B-08, D-05, D-07, G-02 |
| P-12 | Values beyond established limits | complies | D-01 (Pauli excess stated and discussed) |
| P-13 | Processing steps described | departs | C-04; Topic 4 |
| P-14 | Unprocessed data shown | departs | Fig. 3(e) background-subtracted only; Topic 4 |
| P-15 | Robustness to processing choices | complies | D-03 (0.45–0.55 RN thresholds); Fig. 3(h),(i) two windows |
| P-16 | Number of devices per result | complies | five devices named; per-result counts in Topic 8 |
| P-17 | Representative choices disclosed | departs | B-07, D-02 (Fig. 2(e) conditions not stated) |
| P-18 | Scatter fits measurement | complies | Fig. 2(c), 3(f) inset, 3(h) show plausible scatter |
| P-19 | Same value throughout | departs | D-02, D-03; Topic 6 |
| P-20 | Derived numbers recomputable | complies | A-02, C-04, D-01, D-03, E-01 to E-03 recomputed |
| P-21 | Figures show what text says | departs | B-08, D-02 |
| P-22 | Separate panels show different data | complies | Topic 6 |
| P-23 | Zero resistance, residual stated | departs | B-03, B-04 |
| P-24 | Diamagnetic shielding | departs | B-04 (absence noted as optional for single moiré devices) |
| P-25 | Thermodynamic signature | departs | B-04 (optional, as P-24) |
| P-26 | Tc criterion | complies | B-02 |
| P-27 | Field and current response with criteria | complies | B-05, B-07, B-09; D-02 for B// series |
| P-28 | SC from the claimed phase | complies | B-04 (gate-tunable pocket) |
| P-29 | Contact configuration, ohmic contacts | not enough detail to tell | Topic 1 |
| P-30 | R to ρ conversion | not enough detail to tell | Topic 4 |
| P-31 | Hall offsets | complies | antisymmetrization, Topic 4 |
| P-32 | Hall-to-density model tested | departs | C-08, C-11 |
| P-33 | Current uniformity, contact pairs | departs | B-04 (one probe pair) |
| P-34 | Excitation independence | not enough detail to tell | B-05; Topic 3 |
| P-35 | Order parameter measured | departs | C-01, C-08, C-11 (isospin polarization inferred, not measured directly) |
| P-36 | Order of transition, hysteresis intrinsic | complies | C-03 (localized loops, two gates) |
| P-37 | Transition width from inhomogeneity | not enough detail to tell | B-04 |
| P-38 | Disorder as alternative | departs | B-04, A-07, F-02 |
| P-39 | Charge order shown | departs | E-02 (inferred from integer C at ν = 1/2; optional) |
| P-40 | Oscillation window and background | departs | C-04 |
| P-41 | Degeneracy assumptions | complies | C-04 (period recomputed for g = 1 and g = 4) |
| P-42 | Quantized Hall with ρxx → 0, conditions | departs | E-01 to E-03 (temperature, current, accuracy not stated) |
| P-43 | Interference period versus area | departs | B-08 |
| P-44 | QAH quantization and accuracy | departs | E-01 to E-03 (quantization shown; accuracy not stated) |
| P-45 | Invariant from calculation | not enough detail to tell | A-05, A-06 (model parameters in SM) |
| P-46 | Layer number determination | not enough detail to tell | A-01 |
| P-47 | Twist angle and stacking in finished device | not enough detail to tell | A-01, A-02 |
| P-48 | Twist homogeneity | departs | Topic 2 |
| P-49 | Bubbles and wrinkles | not enough detail to tell | Topic 2 |
| P-50 | Dielectric environment compared | complies | F-02, F-05 (D1 and D5 share stacks) |
| P-51 | Gate sweep hysteresis conditions | not enough detail to tell | C-03 (sweep rate not stated) |
| P-52 | Carrier density method | not enough detail to tell | A-02 |
| P-53 | Gate leakage | not enough detail to tell | not reported |
| P-54 | Thermometer and calibration | not enough detail to tell | Topic 3 |
| P-55 | Electron temperature | not enough detail to tell | Topic 3 |
| P-56 | RF filtering | not enough detail to tell | Topic 3 |
| P-57 | Thermometry in field | not enough detail to tell | Topic 3 |
| P-58 | Model form justified | complies | D-03 (standard GL form), B-06 (standard criterion) |
| P-59 | Fixed fit ranges and their effect | departs | D-03 (fit above 40 mK, effect not shown) |
| P-60 | Fit uncertainties | departs | D-03 (threshold range only); C-07 (standard errors given) |
| P-61 | Device yield | departs | Topic 8 |
| P-62 | Variation tied to device properties | departs | F-02 |
| P-63 | Pauli limit computed | not enough detail to tell | D-01 (paper's calculation in Methods; recomputed here) |
| P-64 | BKT exponent versus T | departs | B-06 |
| P-65 | Fraunhofer side lobes | departs | B-08 |
| P-66 | ξ interpretation assumptions | departs | D-04, D-05 |

## Effect on verdicts

No verdict changed.
