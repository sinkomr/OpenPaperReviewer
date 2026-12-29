# Review of "Microwave calibration and temperature response of granular aluminum grown on room-temperature and cooled substrates"

| | |
|---|---|
| Paper | arXiv:2612.17653v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares the sheet kinetic inductance predicted from dc transport with that measured by resonators on six granular-aluminum films, and studies the temperature dependence of the resonance frequencies. The headline results hold: the two inductances agree within 8% for these films under the stated conventions (A-01, B-02, B-03), and the three most resistive films shift down far more at 0.3 K than activated Mattis–Bardeen theory predicts (C-01, C-02, D-07). No Critical or Major problem was found. The findings are corrections and caveats: a sentence about oxygen pressure that the listed numbers contradict, an undescribed aluminum layer on the resonator chips, and a comparison with indium-oxide work that does not use the same fit.

**In plain language.** Circuit designers estimate a film's "kinetic inductance" from a simple resistance measurement. For these six films that estimate matches a direct microwave measurement to within 8%. At very low temperature three of the films still change more than the textbook theory predicts. The paper shows this, but does not say what causes it.

## 2. What the paper establishes

- Agreement of the two determinations within 8% on six films, with measured widths, coupling correction and midpoint T_c (B-02). The transport values, ratios and two of the resonator frequencies were recomputed and agree.
- Microwave values up to 4.01 and 2.06 nH/□ (B-03).
- Using drawn instead of measured widths would create an apparent excess of 30–37% in two etched films (A-06, A-07).
- In C, D and E the downward shift at 0.3 K is 9–11 times the fitted activated prediction (C-01, C-03), its slope is about 3 near 0.2–0.3 K and rises above that (C-02, C-06), and it shows no significant dependence on frequency within a chip (C-07).
- Methods done well: all widths measured; open statement of the sensitivity to the T_c convention and of excess scatter; a window scan of the exponent with jackknife errors; the AIC comparison is limited to what it tests (C-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- A-05 (Contradicted, Minor): "the recorded pressure does not order the resistivity" for D–F. The listed pressures 6.6, 6.9, 7.1 ×10⁻⁶ Torr and resistivities 24 140, 16 920, 4 932 µΩ cm are in exact inverse order. Check the log or reword.
- A-02: resonator chips carry an aluminum feedline and ground plane whose fabrication is not described; feedline gaps on etched chips are not those a wet etch would give. Hall bars may not have seen the same process.
- D-01: "twice the b ≃ 1.6" compares a pure power law with a fit that included an activated term [C-001]. A review refit of Fig. 4 points with that term added gives b ≈ 2.5–3.1 for D and E, window dependent.
- D-02: the global-fit T0 is not the quantity that scales with stiffness in the cited work [C-001], so it shows no departure from that work.
- B-06: the logistic fit misses the R(T) data by about 4% at 4 K; 90% points interpolated from the data give ratios of 1.18 (C), 1.29 (D) and 1.24 (E), against 1.09, 1.16 and 1.11 from the fit. The midpoints agree with the data within 0.01 K.
- B-11: the neglected open-end capacitance is probably a nearly common shift of 2–3%, not a film-dependent scatter.
- A-03: the cooled film's 2.8 nm grain size is larger than the cited 2 nm [C-010]; sample C rests on 15 grains.
- A-04: the cooled film's oxygen trace peaks at the silicon interface (Supplementary Fig. 2(b)).
- C-10 (Cosmetic): one resonator of A does not share the shape claimed for every resonator.
- Reference 8: the title given differs from the Crossref record for that volume and page, "Transition to zero dimensionality in granular aluminum superconducting films" [C-011, record only].

## 6. References

Refs. 3, 4, 10–14 and 16 support the statements they are cited for. Refs. 9 and 15 support theirs in part (D-02, A-03). Refs. 1, 2, 5–8 and 17–21 were checked as records only.

## 7. Methods

Inductance extraction is sound and reproducible from the description; open-end capacitance and permittivity are outside the error bars, as the paper says. The temperature analysis is careful about windows but omits the additive power-law-plus-activated fit. The process for the aluminum layer is missing. Data and code are available on request only.

## 8. What would settle the open questions

1. Process flow for the aluminum and grAl layers, or the resistance of the resonator strips themselves (the paper's Eq. 4).
2. Per-resonator fits of activated plus power-law terms over several windows.
3. Confirmation of the D–F pressure log.
4. Model-free T_c crossings.
5. Power sweeps near 0.3 K, a lower base temperature, and an independent gap measurement.

There are no Critical findings, so no minimal set is needed for them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: agreement within 8% on six films | established |
| B-03: 4.01 and 2.06 nH/□ | established |
| C-01: tenfold excess over MB at 0.3 K | established |
| C-02: slope about 3, steepening, no single power law | established |
| D-07: agreement coexists with non-activated response | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth of the two film classes | 1 | Supported | — | High |
| A-02 | Same deposition and patterning step | 1 | Partially Supported | Minor | Medium |
| A-03 | Grain size | 1 | Partially Supported | Minor | Medium |
| A-04 | TEM line scans | 1 | Partially Supported | Minor | Medium |
| A-05 | Pressure does not order resistivity | 1 | Contradicted | Minor | High |
| A-06 | Effect of using design dimensions | 2 | Supported | — | High |
| A-07 | Squares in etched strips | 1 | Supported | — | High |
| B-01 | Midpoint T_c and its uncertainty | 1 | Supported | — | High |
| B-02 | Agreement within 8% | 2 | Supported | — | Medium |
| B-03 | Largest sheet inductances | 2 | Supported | — | High |
| B-04 | Summary statistics of the discrepancy | 1 | Supported | — | High |
| B-05 | Excess scatter | 1 | Supported | — | High |
| B-06 | Sensitivity to the T_c convention | 2 | Partially Supported | Minor | Medium |
| B-07 | Error in predicted frequency | 1 | Supported | — | High |
| B-08 | No ordering of deviations | 1 | Supported | — | High |
| B-09 | Practical use of Eq. (1) | 2 | Supported | — | Medium |
| B-10 | Gap insensitivity | 1 | Supported | — | High |
| B-11 | Open-end fringing capacitance | 1 | Partially Supported | Minor | Low |
| C-01 | Excess over Mattis–Bardeen | 2 | Supported | — | High |
| C-02 | Slope about 3, steepening | 2 | Supported | — | High |
| C-03 | Activation at a weak-coupling gap is insufficient | 2 | Supported | — | High |
| C-04 | Goodness of fit from χ² | 1 | Supported | — | High |
| C-05 | AIC advantage of the global power law | 1 | Supported | — | High |
| C-06 | Window dependence of the exponent | 1 | Supported | — | High |
| C-07 | No frequency dependence within a film | 2 | Supported | — | Medium |
| C-08 | No exponent for A, B, F | 1 | Supported | — | High |
| C-09 | Low-temperature frequency rise | 2 | Supported | — | High |
| C-10 | Same shape in every resonator | 1 | Partially Supported | Cosmetic | High |
| C-11 | Agreement with Winkel et al. | 1 | Supported | — | High |
| C-12 | Upward shift cannot explain the slope | 1 | Supported | — | Medium |
| C-13 | Accuracy of Eq. (8) | 1 | Supported | — | Medium |
| D-01 | Slope twice that of InOx | 2 | Partially Supported | Minor | Medium |
| D-02 | Global temperature scale does not track stiffness | 2 | Partially Supported | Minor | Medium |
| D-03 | Crossover, limit undetermined | 2 | Supported | — | High |
| D-04 | MB gaps near weak coupling | 1 | Supported | — | High |
| D-05 | Frequency versus material | 2 | Supported | — | Medium |
| D-06 | Stiffness picture | 2 | Supported | — | Medium |
| D-07 | Coexistence | 2 | Supported | — | High |
| D-08 | Drift at 0.15 K | 1 | Supported | — | High |
| E-01 | Prior tests are mostly sputtered | 1 | Supported | — | Medium |
| E-02 | Record inductance for the growth class | 2 | Supported | — | Low |
| E-03 | First test for cooled-substrate grAl | 2 | Supported | — | Low |
| E-04 | Properties of cold growth | 1 | Supported | — | Medium |
| E-05 | Network argument | 1 | Supported | — | High |
| E-06 | Quality factors are not single-photon | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Khvalyuk, A. V. et al. Near-power-law temperature dependence of the superfluid stiffness in strongly disordered superconductors. Phys. Rev. B 109, 144501 (2024) | full_text | confirmed |
| C-002 | Winkel, P. et al. Anomalous frequency shift in low-loss superconducting granular aluminum resonators. Preprint (2026) | full_text | confirmed |
| C-003 | Janík, M. et al. Strong charge-photon coupling in planar germanium enabled by granular aluminium superinductors. Nat. Commun. 16, 2103 (2025) | full_text | confirmed |
| C-004 | Rotzinger, H. et al. Aluminium-oxide wires for superconducting high kinetic inductance circuits. Supercond. Sci. Technol. 30, 025002 (2017) | full_text | confirmed |
| C-005 | Zhang, W. et al. Microresonators fabricated from high-kinetic-inductance aluminum films. Phys. Rev. Appl. 11, 011003 (2019) | full_text | confirmed |
| C-006 | Kamenov, P. et al. Granular aluminum meandered superinductors for quantum circuits. Phys. Rev. Appl. 13, 054051 (2020) | full_text | confirmed |
| C-007 | Levy-Bertrand, F. et al. Electrodynamics of granular aluminum from superconductor to insulator. Phys. Rev. B 99, 094506 (2019) | full_text | confirmed |
| C-008 | Ramos, K. J. et al. Microwave characterization of superconducting coplanar resonators made out of granular aluminium. Preprint (2025) | full_text | confirmed |
| C-009 | Glezer Moshe, A., Farber, E. & Deutscher, G. Granular superconductors for high kinetic inductance and low loss quantum devices. Appl. Phys. Lett. 117, 062601 (2020) | full_text | confirmed |
| C-010 | Deshpande, A. et al. Tuning the superconducting dome in granular aluminum thin films. J. Appl. Phys. 137, 013902 (2025) | full_text | confirmed |
| C-011 | Deutscher, G. et al. Transition to zero dimensionality in granular aluminum superconducting films. J. Low Temp. Phys. 10, 231 (1973) | metadata | unverified |
| C-012 | IRAMIS/CEA seminar abstract: Granular aluminum as a building block for super inductances | none | unverified |

## Appendix C: Limits of this review

- Citation verification is partial: C-011 (record only) and C-012 (not reached) are unverified. No verdict rests on them.
- Cited works were read in preprint versions, in the relevant sections.
- Raw frequency sweeps, temperature data and code were not available; the refit uses points read from Fig. 4.
- The open-end capacitance estimate uses a recalled rule of thumb.
- The priority claims (E-02, E-03) were checked with a few searches only.
