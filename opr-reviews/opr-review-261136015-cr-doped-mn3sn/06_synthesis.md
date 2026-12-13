# Review of "Magnetic phase evolution and Hall effect modulation in Cr-doped stoichiometric Mn3Sn"

| | |
|---|---|
| Paper | arXiv:2611.36015, v1 |
| Notices on the paper | none found (arXiv abstract page, v1 only) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Cr-substituted Mn3Sn crystals from Bi flux with (Mn+Cr):Sn within about 1 % of 3:1. It shows by magnetometry that 4–5 % Cr removes the transition to the incommensurate helical phase, and that 8–15 % Cr adds a field-induced ferromagnetic-like component below ~200–250 K. It reports anomalous Hall switching fields of 20–80 Oe at 300 K for 4–5 % Cr, and a switching field that doubles on cooling for 8 % Cr. These results stand. Two headline claims stand only in narrower form. First, the "order of magnitude" reduction of the coercive field "to a record value": no undoped crystal was measured, and the x ≈ 0.04 value (80 Oe) equals the undoped Bi-flux value the paper itself plots. The 20 Oe value, from one loop on one crystal, is the size of an uncorrected magnet remanent field. Second, the neutron-based "phase transition near 170 K with a reduction in symmetry": the zero-field diffraction fits Cmc′m′ as well as C2′/c′, and the paper describes the canting as field-induced. The single most important reason is that both headline comparisons lack the control measurement that would decide them: an undoped crystal measured the same way, and diffraction in field.

**In plain language.** The authors made very pure, correctly proportioned crystals of a magnetic material known for a large Hall voltage, and added small amounts of chromium. A little chromium keeps the material in its useful magnetic state down to low temperatures, and the field needed to flip the Hall voltage is small. Whether chromium makes it smaller than in the pure crystal, and smaller than any other report, is not yet shown. The claim that more chromium changes the magnetic symmetry rests on magnetisation data in a field; the neutron data cannot tell the two symmetries apart.

## 2. What the paper establishes

- **Near-stoichiometric crystals (A-01, A-02, A-04).** ICP-OES on every crystal gives (Mn+Cr) site occupancies of 99.5–100.6 %, which bounds any Mn excess at δ ≲ 0.015 at 2σ. The per-run data are published, and the means recompute exactly. This is the paper's main methodological strength over earlier Cr-doping studies (E-03, confirmed for [11]).
- **Suppression of the incommensurate phase (B-03, B-04).** Four separately grown crystals with 4.4–4.7 % Cr (B–E, including those shown only in the SI) lack the ~285 K step of the undoped crystal. The AHE of x = 0.04 persists to 5 K, a second, independent line of evidence. Because the x = 0.05 crystal has occupancy 100.02 ± 0.38 %, the stabilisation does not need Mn excess on Sn sites.
- **Field-induced FM-like component for x ≥ 0.08 (B-05, B-08)**, largest at x = 0.08, seen in both orientations.
- **AHE phenomenology (C-01, C-03, C-08).** Non-monotonic zero-field AHE for x = 0.04 and monotonic AHE for x = 0.08 and 0.13, consistent between Figs. 3(a) and 4. For x = 0.08, Bc rises from ~520 Oe at 350 K to ~1030 Oe at 100 K (read from Fig. 4b), far beyond any field-calibration effect.
- **Neutron refinements at 473 and 300 K (D-01, D-02)** agree with the known P63/mmc and Cmc′m′ structures. At 10 K the C2′/c′ model fails (D-06).
- The zero-field AHE protocol (field-cooling at ±7 T, antisymmetrisation) is stated clearly. The ICP exclusion criteria are disclosed.

## 3. Main problems

### 3.1 Critical

None. Both headline claims that fall short stand in a narrower form (Major).

### 3.2 Major

**M1. The "order of magnitude" and "record" coercive-field claims (C-06, C-05).**
- *Abstract vs evidence.* No undoped crystal from this work was measured by AHE, so the reduction is measured against literature values (Fig. 3c). Among those, the undoped Bi-flux crystal [21] is plotted at ~80 Oe. That equals the paper's x = 0.04 value (80–84 Oe), and the abstract attributes the reduction to "x ≈ 0.04". For x = 0.05 (20 Oe), the reduction relative to [21] is a factor ~4. The Results text itself says "at least two-thirds smaller", not an order of magnitude.
- *Field calibration.* The paper does not say whether the remanent field of the PPMS magnet was measured or corrected. In superconducting magnets, flux trapped in the windings can approach 30 Oe and makes apparent loops narrower (C-007). A 20 Oe value from one loop is therefore established only as "below ~50 Oe".
- *Sample variation.* x = 0.04 (4.39 % Cr) and x = 0.05 (4.74 % Cr) differ by a factor ~4 in Bc and 40 % in ρH, with one crystal each. Variation between samples is thus at least as large as the doping effect between them.
- *Text error.* The comparison text attributes "Bc = 80 Oe" to Nakatsuji et al. [1]. The paper's own Fig. 3(c) places the same work ([14]) at ~450 Oe, and that work's abstract says switching takes "a few hundred oersted" (C-07, Contradicted; C-001).
- *Would resolve:* AHE loops on the undoped crystal A and on crystals C/D (same composition as E), in the same set-up, with the remanent field measured.

**M2. The symmetry reduction Cmc′m′ → C2′/c′ "near 170 K" (D-04).**
- The paper states that at 120 K Cmc′m′ "also describes the data well" and C2′/c′ "fits equally as well". χ²r for Cmc′m′ at 120 K is not given. The extra parameter, µc, is "undetermined".
- Fig. 5's caption says the canting "is only present in case of an applied magnetic field". The text says the zero-field state reverts to the IT-AFM remanence. The neutron data are zero-field.
- The neutron data exist at three temperatures only, so they do not locate a transition. The transition temperature is given as 170 K (Abstract), 250 K and 180 K (Results), and 180 K (Conclusion).
- [12]'s calculations, which the paper also cites, find no stable out-of-plane component at 8.33 % Cr in zero field (C-004).
- *Established:* a field-induced FM-like component below ~200–250 K, with zero-field diffraction compatible with, but not requiring, C2′/c′.
- *Would resolve:* in-field neutron diffraction across 100–250 K, with χ² given for both groups.

## 4. Minor and cosmetic points

- A-03: SEM-EDX disagrees with ICP for x = 0.04 (2.79 vs 4.39 % Cr). EDX occupancies are 1–4 % below ICP. Table I's "refined x" uses the ICP+EDX mean, although its caption says it follows from ICP.
- A-05: the growth route of [14] is given as Czochralski (p. 2) but plotted as Sn-flux (Fig. 3c). Not checkable in the source (Cannot Evaluate).
- A-06: Yano et al.'s crystal is quoted as Mn2.888Cr0.112Sn, which is exactly 3:1, yet is said to contain a Mn surplus.
- B-06: the "restored at zero field" statement holds at 125 K and 300 K. At 5 K, Fig. S5(c) shows a hysteretic remanent component, unresolved with ~500 Oe field steps.
- B-07: "abrupt first order change" — no evidence about the order of the transition is presented.
- C-02, C-14: the intrinsic Berry-curvature attribution and the link to the predicted x = 0.0417 enhancement are not tested. ρxx and σxy are not reported. Of the two crystals near 4.17 % Cr, x = 0.05 has the lowest ρH.
- C-04: the ρH scale depends on a geometry described as van der Pauw but applied to bulk rods, with no thickness given.
- C-09: Table S5 (x = 0.08: 504 Oe; x = 0.13: 434 Oe) does not match Fig. 3(b) as read (~710, ~545 Oe). The two 300 K loops of x = 0.08 (Figs. 3b, 4b) differ by ~120 Oe.
- C-10: the 10 K "exchange bias" offset (~140 Oe) has no stated cooling field and no reversed-field control. The loop may be unsaturated.
- C-11: "close to a phase boundary of some kind" is not testable as written.
- C-12, C-13: the carrier density uses a single-band fit, which the SI itself says breaks down, with no separation of a field-linear anomalous term. The attribution to Fermi-level tuning rests on it.
- C-15: the comparison of AHE and magnetisation coercivities is not possible with M(H) sampled in ~500 Oe steps.
- D-05: "increasingly stable at zero field with decreasing temperature" has no support (µc undetermined; χ²r rises).
- D-07: the field at which the H∥c moments are taken is not stated.
- E-01: "reducing dissipation in future AFM devices" — no device or current-switching measurement.
- E-02: "vastly tunable" — reproducibility at fixed x is not shown.
- Cosmetic: [1] and [14] are duplicates; [8] has no venue; [23] has no authors; λ is 1.179 Å (Methods) vs 1.178 Å (Table II); "290 K" vs ~284 K in Fig. 2; "respectfully" for "respectively"; "1020 cm−3" for 10^20 cm⁻³ in the extracted text.

## 6. References

- [1]/[14] Nakatsuji et al. (abstract only, C-001): supports the 0.002 µB weak moment and switching at "a few hundred oersted". It does not support the "Bc = 80 Oe" attributed to it. Growth method and carrier density not readable.
- [10] Yano et al. (abstract, C-002): supports Cr-induced stabilisation of the AHE. Mn surplus, Bridgman growth and Bc not checkable.
- [21] Park et al. (abstract, C-003): supports near-stoichiometric Bi-flux growth (x = 0.01). The plotted Bc not checkable.
- [12] Zhang et al. (full text, C-004): supports the cited x = 0.0417 enhancement and coplanar convergence, as theory.
- [29] Liu et al. (full text, C-005): supports Mn-on-Sn-induced non-coplanarity. It does not address stabilisation against the helical phase (supports in part).
- [11] Liu et al. (abstract, C-006): supports the 3.1:0.9 composition.
- All 33 references with identifiers matched their records; no notices were found. [23] was not checkable.

## 7. Methods

- Growth and composition are reported in detail. The ICP per-run data allow recomputation. Gaps: no blanks or reference materials, post hoc exclusions, the EDX discrepancy for x = 0.04, and no XRD (Topic 1).
- The magnetometry is adequate for the phase classification. The field resolution near zero is too coarse for coercivity comparisons. No masses or demagnetisation correction are given (Topic 2).
- The transport is clearly described for the zero-field protocol. Gaps: geometry and thickness, ρxx, field resolution and remanent field (Topic 3).
- The neutron data are sound at 473 and 300 K. At 120 K they do not discriminate between the models, and there is no temperature scan or in-field data (Topic 4).
- One crystal per composition for transport, against four crystals for the low-doped magnetometry (Topic 5).
- Several values differ between sections (Topic 6). No data availability statement (Topic 7).

## 8. What would settle the open questions

1. **(Resolves M1)** AHE loops at 300 K on the undoped Bi-flux crystal A and on crystals C, D, E, with the magnet's remanent field measured under the same field history.
2. **(Resolves M2)** Neutron diffraction of x = 0.08 in an applied field across 100–250 K, with χ² for Cmc′m′ and C2′/c′ on the same reflections, and a temperature scan of a µc-sensitive reflection.
3. ρxx(T) for all transport crystals, to give σxy and test the Berry-curvature attributions (C-02, C-14) and the carrier analysis (C-12).
4. Fine-step M(H) near zero field on the transport crystals, in the same field direction (C-15, B-06).
5. Loops at 10 K after ±B field-cooling for x = 0.08 (C-10).
6. A single defined transition temperature for x = 0.08, and Bc values matching the figures (Topic 6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Bi-flux crystals have stoichiometric 3:1 occupancy | established |
| B-03: x = 0.04–0.05 shows no incommensurate transition | established |
| B-04: IT-AFM stabilised by Cr in stoichiometric crystals, Mn-on-Sn not required | established |
| B-05: higher doping gives an FM-like component below ~250 K | established |
| C-06: Bc reduced by an order of magnitude to a record value | established in part |
| C-08: strong T dependence of Bc for x = 0.08 | established |
| D-04: transition near 170 K with symmetry reduction Cmc′m′ → C2′/c′ | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stoichiometric 3:1 occupancy | 2 | Supported | none | Medium |
| A-02 | Cr substitutes on Mn site | 2 | Supported | none | Medium |
| A-03 | SEM-EDX agrees with ICP | 1 | Partially Supported | Minor | High |
| A-04 | Bi flux facilitates stoichiometry | 1 | Supported | none | Medium |
| A-05 | Czochralski δ = +0.02 [14] | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Yano crystal has Mn surplus | 1 | Unsupported | Minor | Medium |
| B-01 | Undoped transition at 290 K | 1 | Supported | none | High |
| B-02 | 150 K anomaly, spin glass ~40 K | 1 | Supported | none | Medium |
| B-03 | No incommensurate transition, x = 0.04–0.05 | 2 | Supported | none | High |
| B-04 | Stabilisation without Mn-on-Sn | 2 | Supported | none | Medium |
| B-05 | FM-like component below 250 K, x ≥ 0.08 | 2 | Supported | none | High |
| B-06 | FM component field-induced, restored at zero field | 2 | Partially Supported | Minor | Medium |
| B-07 | Abrupt first-order change | 2 | Unsupported | Minor | High |
| B-08 | FM largest at x = 0.08 | 1 | Supported | none | High |
| C-01 | Non-monotonic AHE, x = 0.04 | 1 | Supported | none | High |
| C-02 | Intrinsic Berry-curvature origin | 2 | Unsupported | Minor | Medium |
| C-03 | Monotonic AHE, x = 0.08, 0.13 | 1 | Supported | none | High |
| C-04 | ρH 2.3–3.3 µΩ cm matches reports | 1 | Partially Supported | Minor | Medium |
| C-05 | Bc 80 Oe and 20 Oe | 2 | Partially Supported | Major | Medium |
| C-06 | Order-of-magnitude reduction to record | 2 | Partially Supported | Major | Medium |
| C-07 | Nakatsuji Bc = 80 Oe | 1 | Contradicted | Minor | Medium |
| C-08 | Bc of x = 0.08 doubles 350→100 K | 2 | Supported | none | High |
| C-09 | Table S5 Bc values | 1 | Partially Supported | Minor | Medium |
| C-10 | Exchange bias at 10 K | 2 | Unsupported | Minor | Medium |
| C-11 | x = 0.08 near a phase boundary | 2 | Unsupported | Minor | Medium |
| C-12 | Carrier density ~10^20 cm⁻³ | 1 | Partially Supported | Minor | Medium |
| C-13 | Fermi-level tuning | 2 | Unsupported | Minor | Medium |
| C-14 | Zhang x = 0.0417 explains behaviour | 2 | Unsupported | Minor | High |
| C-15 | AHE decoupled from magnetisation | 2 | Unsupported | Minor | Medium |
| D-01 | P63/mmc at 473 K | 1 | Supported | none | High |
| D-02 | Cmc′m′ at 300 K | 1 | Supported | none | Medium |
| D-03 | C2′/c′ describes 120 K data | 2 | Supported | none | Medium |
| D-04 | Transition ~170 K with symmetry reduction | 2 | Partially Supported | Major | High |
| D-05 | C2′/c′ increasingly stable at zero field | 2 | Unsupported | Minor | High |
| D-06 | C2′/c′ inadequate at 10 K | 1 | Supported | none | Medium |
| D-07 | H∥c moments at 125 K and 5 K | 1 | Partially Supported | Minor | Medium |
| D-08 | ab-plane FM 0.00105 µB at 300 K | 1 | Supported | none | Medium |
| D-09 | Weak moment 0.002–0.003 µB per Mn | 1 | Supported | none | Medium |
| E-01 | Reducing dissipation in devices | 2 | Unsupported | Minor | High |
| E-02 | Vastly tunable spintronic properties | 2 | Partially Supported | Minor | Medium |
| E-03 | Prior Cr studies off-stoichiometric | 1 | Partially Supported | Minor | Medium |

Counts: 18 Supported, 11 Partially Supported, 10 Unsupported, 1 Contradicted, 1 Cannot Evaluate (41 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nakatsuji, Kiyohara, Higo, Nature 527, 212 (2015) | abstract | confirmed |
| C-002 | Yano et al., Cryst. Growth Des. 24, 6124 (2024) | abstract | confirmed |
| C-003 | Park et al., J. Mater. Chem. C 13, 11869 (2025) | abstract | confirmed |
| C-004 | Zhang et al., arXiv:2610.09727 (2026) | full_text | confirmed |
| C-005 | Liu et al., arXiv:2603.13718 (2026) | full_text | confirmed |
| C-006 | Liu et al., J. Phys. D 53 (2020), doi:10.1088/1361-6463/ab6cd2 | abstract | confirmed |
| C-007 | Sawicki, Stefanowicz, Ney, Semicond. Sci. Technol. 26, 064006 (2011), arXiv:1101.4764 | full_text | confirmed |
| C-008 | Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), arXiv:0904.4154 | full_text | confirmed |

Citation verification is `all`: every outside source this review relies on was opened (full text or abstract) and confirmed. Statements the paper attributes to [10], [21] and [1]/[14] beyond what their abstracts say (Mn surplus, Bridgman growth, Bc values, growth method) could not be checked; the review treats them as unchecked (A-05 Cannot Evaluate, A-06 and E-03) and rests no verdict on them. References [4], [15], [17], [22], [33] and [35], which the paper cites, were not opened, and no verdict rests on them.

## Appendix C: Limits of this review

- Full texts of [1]/[14] (Nature paywall), [10] (publisher 403; repository host not reachable) and [21] (publisher host not reachable) were not read; only abstracts.
- No raw data are available. All Bc values, transition temperatures and moments "read from the figure" are plot readings at 300–600 dpi, with an estimated error of ±50 Oe for Bc and ±5 K for temperatures.
- The supplementary material was complete (bundled in the PDF).
- No sub-agents were available; all phases, including Phase 7, ran in one agent, so verification was not done in a fresh context.
