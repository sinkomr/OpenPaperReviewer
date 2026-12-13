# Review of "Quantum Fluctuations drive Emerging Bosonic Quantum Phases in a Moiré Flatband Superconductor"

| | |
|---|---|
| Paper | arXiv:2611.17882, v1 (submitted 13 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page, checked 2026-12-12) |
| Review | standard; 2026-12-12 to 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on a dual-gated alternating twisted trilayer graphene device (θ ≈ 1.3°) and claims that quantum phase fluctuations organize its superconductivity and a bosonic superconductor-insulator transition (SIT). The data establish a 2D BKT superconductor, strongest near ν ≈ 2.5 where a resistance maximum appears at higher temperature, and a perpendicular-field-tuned transition to a weak insulator with a temperature-independent crossing at Bc = 0.345 T and an approximate scaling collapse (zνB ≈ 2.3) between 0.3 and 1.1 K. What is not established is that the insulator is bosonic, that pairs form at ~6 K, or that zνB signals quantum percolation. The single most important reason: the critical resistance Rc ≈ 0.62RQ is the device's field-independent normal-state resistance (Fig. 2a), and several of the "bosonic" signatures (Rc of order RQ, high-bias convergence, the 6 K scale) are features of that one normal-state curve, while the others (lnT, zero-bias peak, near-zero Hall) have untested fermionic or heating explanations.

**In plain language.** The authors made a superconducting device from three twisted graphene sheets and switched its superconductivity off with a magnetic field. The switching looks like a genuine quantum phase transition. They argue that electron pairs survive into the non-superconducting state and simply stop moving together, but the measurements shown could also be explained by ordinary unpaired electrons and by the device warming under current. A direct test of whether pairs are present was not done.

## 2. What the paper establishes

- A gate-tunable 2D superconductor with zero resistance from ν ≈ 2 to 3.3 at 60 mK, a dome with maximum Tc ≈ 1.2 K near ν ≈ 2.5, Fermi-liquid T² behaviour on the underdoped side, and a BKT transition at ≈1.05 K consistent with the resistive Tc (A-01 to A-04, A-06). The Tc criterion and its error band are stated (Methods Topic 8).
- A resistance maximum near ν ≈ 2.5 at 2-7.5 K coinciding with the Tc maximum (B-01), and two temperature scales at ν = 2.5: a shallow resistance minimum near 6 K and Tc ≈ 1.2 K (B-03).
- A perpendicular-field-tuned transition with a crossing at Bc = 0.345 T and Rc = 3980 Ω = 0.617RQ, constant from 0.3 to 1.9 K (C-01), and a reasonable collapse over 0.3-1.1 K (C-03, narrower form).
- In the insulating state: near-zero Hall on a kΩ scale (D-01), a lnT rise over ~1.2 decades (D-03) that is not weak localization (D-04), a zero-bias dV/dI peak (D-07), and saturation near 6.8 kΩ = 1.05RQ at 1-4 T below ~0.3 K (B-06, D-10).
- Similar insulating nonlinear behaviour under in-plane field (E-01), and a common high-bias dV/dI ≈ 4 kΩ on both sides up to ~6 K (E-04).
- An accurate description of the closest prior TTG work (C-07).

## 3. Main problems

### 3.1 Critical

These four headline claims are interpretations whose narrower observational forms are registered, and stand, as separate claims (B-03, C-03, E-04, and for F-05 the field-tuned transition itself, C-01); the interpretations themselves are not established.

**Pairing at ~6 K is not shown (B-04; also D-06, F-04).** T* is a shallow resistance minimum (a few percent; Fig. 1b, Fig. 3e inset), insensitive to field up to 1 T (Fig. 2a). No probe of pair amplitude is shown. The coincidence with T∆ and with the end of the high-bias plateau comes from the same normal-state curve. Resolve with tunnelling, Nernst or diamagnetism measurements across 6 K.

**zνB ≈ 2.3 does not identify quantum percolation (C-04).** A single exponent product without an uncertainty does not identify a mechanism, and the paper's own doping-driven SIT gives 1.5. [68] (C-003, full text) found 2.3 ± 0.2 only for strong insulators with Rc ≈ RQ, whereas films with Rc close to the normal-state resistance and weak insulators, as here (Fig. 2a), gave ≈1.3. [69] (C-004, abstract) concerns quantum Hall plateau transitions. Resolve with an uncertainty, a fixed 4/3 vs 7/3 comparison, and devices with different disorder.

**High-bias convergence does not show shared paired carriers (E-05).** At 200 nA both branches are well above Ic, and the common value is ρN; Joule power ≈160 pW gives an electron temperature estimated at order 2-3 K, inside the 2-6 K plateau. No heating analysis is given. Resolve with an electron-temperature calibration under bias.

**"Clean platform" (F-05).** No disorder metric is given; ρN ≈ 4 kΩ implies kF·l ≈ 3; the paper's model relies on emergent puddles, and twist-angle disorder in TTG is documented in [64] (C-007). Resolve with a mean free path and twist-angle homogeneity across contact pairs.

### 3.2 Major

**The "universal" critical resistance is the normal-state resistance (C-02, D-12, E-05, E-03).** In Fig. 2(a) every curve from 0 to 1 T converges to ≈3.9-4.0 kΩ between ~3 and 6 K; Rc = 3980 Ω equals this value, and the high-bias dV/dI on both branches (Fig. 3e) is the same number. A separatrix at ρN is expected when the field does not change the normal state, so 0.62RQ is a property of this device's disorder and filling, not a universal constant; the text itself says Rc is "not expected to be strictly universal" (p. 5) while the abstract calls it "universal". In [68] (C-003, full text), films whose Rc is well below RQ and close to ρN fall on the weak-disorder branch. Resolve with Rc from devices or fillings with different ρN.

**zνB ≈ 2.3 is given without uncertainty or robustness tests (C-03).** No fit procedure, error or window dependence is reported; the window stops at 0.3 K although curves on both sides of Bc flatten below it (Fig. 2a: 0.2 T and 0.3 T saturate at ≈1.7 and ≈3.4 kΩ instead of reaching zero). The collapse itself (Fig. 2c) is reasonable. Resolve with a quoted uncertainty and window and Bc sensitivity.

**The bosonic character of the insulator is not established (D-12, with D-02, D-05, D-08, D-11).** Near-zero Hall is expected for an ordinary carrier density (≈0.25 kΩ at 1 T, ~4% of Rxx; D-02), and Fisher's theory [62] (C-002) predicts a finite Hall resistivity at the transition. The lnT and the zero-bias anomaly are produced, in the paper's own source [67] (C-005, full text), by Coulomb effects in normal-metal grains, equivalent to Altshuler-Aronov corrections (C-008), with lnT unaffected by field. The zero-bias peak is not separated from self-heating. In a closely related TTG device a weak insulator with Rc ≪ RQ was attributed to Anderson localization (C-007); the paper does not say what distinguishes its device. Resolve with a probe of pair charge (h/2e periodicity in a patterned array, shot-noise charge) in the insulating state.

**"Nearly quantized" RQ saturation (D-11).** The low-T saturation value depends on field (≈4.7, ≈5.4, ≈6.7 kΩ at 0.4, 0.5, 1 T in Fig. 2a), and flattening below ~0.3 K also occurs below Bc, pointing to a common low-temperature cutoff (anomalous metal or electron temperature). No geometric-factor uncertainty or electron-temperature check is given.

**Replication and the in-plane-field transition are in missing supplementary material (C-05, E-02).** The abstract's "driven by both out-of-plane and in-plane magnetic fields" and the "universality" across contacts and a second device rest on SM Notes 3 and 7, which were not supplied.

## 4. Minor and cosmetic points

- A-05: "half filling" for ν = 2.5 depends on an unstated convention (half filling of the conduction flat band is usually ν = 2).
- B-02: the "density wave" identification has no evidence beyond a resistance maximum.
- B-05: "U/t ~1" is stated without evidence or citation.
- D-06: the T∆ = T* coincidence is a feature of one normal-state curve.
- E-03: equal Rc for both field directions is expected if Rc = ρN.
- F-01, F-03: the two-channel model is qualitative; parameters and the Idc → ε mapping are in the SM.
- B-07, C-06, D-09, F-02: rest only on missing SM Notes.
- Fig. 2(c) axis unit "T/K^2.3" should be T/K^(1/2.3) (cosmetic).
- Data are "openly available" with no location given.
- Fig. 3(a) panel label "T = 60 mk" (lower-case k; cosmetic).

## 5. Concerns raised at intake

Standard review; no concerns were given.

## 6. References

All 69 reference-list entries with identifiers match their records (scripts/verify_citations.py); [23] matched separately; [47] is a placeholder; [70] not checked. Crossref lists correction notices on [7] and [50]; neither supports a claim judged here. Deep-dives: [64] Mahapatra et al. (C-007, full text) supports the paper's description of it, and also reports a fermionic reading of a similar weak insulator; [68] Steiner et al. (C-003, full text) supports zν ≈ 2.3 = quantum percolation only on a branch whose markers ATTG does not share (supports in part); [67] Efetov-Tschersich (C-005, full text) gives lnT and a ZBA for normal-metal grains (supports in part); [62] Fisher (C-002, abstract) supports; [34] Fisher et al. (C-001, abstract), [69] Lee-Wang-Kivelson (C-004, abstract) and [66] Lee-Ramakrishnan (C-006, abstract) support in part. Uncited but relevant: Altshuler-Aronov-Lee 1980 (C-008, abstract). Not read: [54], [55], [59]-[61], [63], [71], [72].

## 7. Methods

Sound: the superconducting baseline (zero resistance, stated Tc criterion with error band, BKT analysis; Topic 8). Gaps: no electron-temperature or heating control while low-T saturation and nonlinear features carry the argument (Topic 2, the most consequential); scaling without uncertainty or robustness tests (Topic 3); alternatives argued rather than tested (Topic 4); geometric factor not given while values are compared with RQ (Topic 1); one main device with replication in missing SM (Topic 5); model parameters undisclosed (Topic 6); no data location and missing SM (Topic 7).

## 8. What would settle the open questions

1. A probe sensitive to pair charge or amplitude in the insulating state and across T* (tunnelling gap, h/2e periodicity in a patterned array, shot-noise charge, Nernst) (B-04, D-12, F-04).
2. Electron-temperature calibration under bias and below 0.3 K, mapping dV/dI(Idc) onto R(T) (D-08, D-11, E-05, C-03).
3. Rc and zνB with uncertainties from devices or fillings with different normal-state resistance, including window and Bc sensitivity and a 4/3 vs 7/3 comparison (C-02, C-03, C-04).
4. Supplementary Notes 1-7 and the model fitting section (C-05, E-02, B-07, C-06, D-09, F-02).
5. Antisymmetrized Hall data at fine resolution, compared with the normal-state Hall coefficient (D-02).
6. Comparison of the lnT slope with electron-interaction theory (D-05).

Smallest set for the Critical findings: item 1 (B-04, and the pair basis of C-04), item 2 (E-05), item 3 (C-04), and for F-05 a disorder measure (mean free path, twist-angle homogeneity across contact pairs).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-04: phase fluctuations as the organizing principle | established in part |
| B-01: resistance peak at ν ≈ 2.5 coexisting with maximum Tc | established |
| B-03: two temperature scales (~6 K, ~1 K) | established |
| B-04: ~6 K is a pairing temperature | not established |
| D-12: compelling evidence of a bosonic SIT for both field directions | established in part |
| C-02: universal Rc ≈ 0.62RQ | established in part |
| C-03: finite-temperature scaling with zνB ≈ 2.3 | established in part |
| C-04: zνB ≈ 2.3 reflects quantum-percolative collapse | not established |
| D-11: nearly quantized RQ saturation | established in part |
| D-01, D-03, D-07: near-zero Hall, lnT, zero-bias peak | established (as observations) |
| E-02: same in-plane scaling | not established (supplementary material missing) |
| E-05: same paired degrees of freedom at large bias | not established |
| F-05: clean platform | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dual-gate n, D control | 1 | Supported | none | High |
| A-02 | Zero resistance ν = 2-3 at 60 mK | 1 | Supported | none | High |
| A-03 | Fermi-liquid T² underdoped | 1 | Supported | none | High |
| A-04 | Tc agrees with TBKT | 1 | Supported | none | Medium |
| A-05 | Optimal at "half filling" | 1 | Partially Supported | Minor | Medium |
| A-06 | Phase fluctuations matter in 2D (background) | 1 | Supported | none | Medium |
| B-01 | Peak at ν ≈ 2.5 with max Tc | 2 | Supported | none | High |
| B-02 | Peak is a density wave | 2 | Unsupported | Minor | Medium |
| B-03 | Two scales T* ≈ 6 K, Tc ≈ 1.2 K | 2 | Supported | none | High |
| B-04 | T* is pairing | 3 | Unsupported | Critical | Medium |
| B-05 | U/t ~ 1 | 2 | Unsupported | Minor | High |
| B-06 | 6.8 kΩ in field near RQ | 1 | Supported | none | High |
| B-07 | Peaks at D = 0 and second device | 1 | Cannot Evaluate | Minor | High |
| C-01 | Crossing Bc = 0.345 T, Rc = 3980 Ω | 2 | Supported | none | High |
| C-02 | Universal Rc ≈ 0.62RQ | 2 | Partially Supported | Major | High |
| C-03 | FTS collapse zνB = 2.3 | 2 | Partially Supported | Major | Medium |
| C-04 | Quantum-percolative collapse | 3 | Unsupported | Critical | Medium |
| C-05 | Replication across contacts, second device | 2 | Cannot Evaluate | Major | High |
| C-06 | Doping SIT zνB = 1.5 | 2 | Cannot Evaluate | Minor | High |
| C-07 | Prior moiré SITs fermionic or Mott-obscured | 1 | Supported | none | Medium |
| D-01 | Hall near zero | 1 | Supported | none | Medium |
| D-02 | Hall supports localized bosons | 2 | Unsupported | Minor | Medium |
| D-03 | lnT, not activated | 1 | Supported | none | High |
| D-04 | Field rules out WL | 1 | Supported | none | High |
| D-05 | lnT from pair phase fluctuations | 2 | Unsupported | Minor | Medium |
| D-06 | T∆ ≈ T*, same origin | 2 | Partially Supported | Minor | Medium |
| D-07 | Zero-bias peak above Bc | 1 | Supported | none | High |
| D-08 | ZBA from localized-pair phase fluctuations | 2 | Unsupported | Minor | Medium |
| D-09 | ZBA strongest at highest-Tc D | 2 | Cannot Evaluate | Minor | High |
| D-10 | Saturation near 6.8 kΩ | 1 | Supported | none | High |
| D-11 | Nearly quantized RQ | 3 | Partially Supported | Major | Medium |
| D-12 | Bosonic SIT, both field directions | 3 | Partially Supported | Major | Medium |
| E-01 | In-plane insulating nonlinearity | 1 | Supported | none | Medium |
| E-02 | In-plane FTS identical | 2 | Cannot Evaluate | Major | High |
| E-03 | Same phase-fluctuation regime for both fields | 2 | Unsupported | Minor | Medium |
| E-04 | High-bias dV/dI ≈ 0.62RQ to ~6 K | 1 | Supported | none | High |
| E-05 | Shared paired degrees of freedom | 2 | Unsupported | Critical | Medium |
| F-01 | Model captures data | 2 | Partially Supported | Minor | Medium |
| F-02 | G_inc fits, C* grows | 2 | Cannot Evaluate | Minor | High |
| F-03 | Powerful evidence from nonlinear + model | 2 | Unsupported | Minor | Medium |
| F-04 | Organizing principle | 3 | Partially Supported | Major | Medium |
| F-05 | Clean platform | 2 | Unsupported | Critical | Medium |

Counts: 17 Supported, 8 Partially Supported, 11 Unsupported, 0 Contradicted, 6 Cannot Evaluate (42 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fisher, Weichman, Grinstein, Fisher, PRB 40, 546 (1989) [34] | abstract | confirmed |
| C-002 | Fisher, PRL 65, 923 (1990) [62] | abstract | confirmed |
| C-003 | Steiner, Breznay, Kapitulnik, PRB 77, 212501 (2008) [68] | full_text | confirmed |
| C-004 | Lee, Wang, Kivelson, PRL 70, 4130 (1993) [69] | abstract | confirmed |
| C-005 | Efetov, Tschersich, PRB 67, 174205 (2003) [67] | full_text | confirmed |
| C-006 | Lee, Ramakrishnan, RMP 57, 287 (1985) [66] | abstract | confirmed |
| C-007 | Mahapatra et al., arXiv:2507.10687 (2025) [64] | full_text | confirmed |
| C-008 | Altshuler, Aronov, Lee, PRL 44, 1288 (1980) (uncited) | abstract | confirmed |
| C-009 | Hebard, Fiory, PRL 50, 1603 (1983) [53] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material (SM Notes 1-7 and the model fitting section) was not supplied and is not among arXiv ancillary files; six claims are Cannot Evaluate for this reason.
- Four sources were read at abstract level only (C-001, C-002, C-004, C-006, plus C-008); APS full text was not reachable (HTTP 403). C-009 (BKT benchmark) was checked as a record only.
- References [54], [55], [59]-[61], [63], [71], [72] and the BKT references were not opened; statements touching them rest on the paper or on established practice.
- Figure values were read from rendered pages at up to 400 dpi; no raw data were available.
- The heating and kF·l estimates are order-of-magnitude calculations by the reviewer, not measurements.
- The review was run in a single agent without sub-agents; Phase 7 was not done in a fresh context.
- The run was interrupted by a usage limit after Phase 4 files were written and resumed at Phase 3.
