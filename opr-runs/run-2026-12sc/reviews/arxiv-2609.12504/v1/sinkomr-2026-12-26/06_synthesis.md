# Review of "Spin-polarized Superconductivity and High-Chern Insulators in Twisted Rhombohedral Graphene Family"

| | |
|---|---|
| Paper | arXiv:2609.12504, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in four twisted bilayer–rhombohedral-multilayer devices (2+4 twice, 2+5, 2+6). It shows high-Chern-number insulators in the 2+4 and 2+5 devices, and many gate regions with sharp resistance drops, some induced or enhanced by an in-plane field up to 2 T, a few reaching zero resistance in 2+5. These observations largely stand. Four statements are wider than the data: 2+6 is listed with systems having high Chern insulators but shows only an unquantized anomalous Hall response; a dependence of the Chern number on layer number is not shown; the spin polarization of the superconductivity is inferred, not measured; and the argument that finite resistance is not due to inhomogeneity is not borne out by the contact-pair data. The most important reason for caution is that the headline "spin-polarized superconductivity" rests on indirect in-plane-field arguments and, for most regions, on states that do not reach zero resistance.

**In plain language.** The authors stacked thin sheets of carbon with a slight twist and found two interesting electrical behaviours in the same kind of material: edge currents with no magnet, and regions where resistance drops sharply at very low temperature. The first is convincing for three of the four devices. The second is convincing where resistance reaches zero, which happens in only some places. The claim that the paired electrons all spin the same way is a plausible reading, not a measurement.

## 2. What the paper establishes

- Chern insulators: C = 3 and C = 4 at one electron per moiré cell in 2+4 devices and C = 4 in 2+5, with hysteresis and slopes that agree (B-01, B-02, B-03, B-04). The 2+5 value departs from the C = n rule of monolayer-based stacks (B-06).
- A C = 7/3 response persists at B∥ = 1 T (B-07).
- Chern states and superconducting or superconducting-like regions occur in the same 2+4 and 2+5 devices (C-01, F-02).
- Zero-resistance regions in 2+5 (C-04), and large resistance drops with critical current and B⊥ suppression in SCL1 of 2+4_1 (C-03).
- In-plane field suppresses, enhances or induces different regions (D-01, C-10, C-11), and many persist several times above the Pauli estimate, which is consistent with triplet pairing (D-02, D-03).
- Coherence lengths far exceed the carrier spacing (E-04), which also argues against a network of single-moiré-cell puddles (E-06).
- Methods done well: the finite-resistance states are labelled separately; the critical-field threshold is varied; model parameters are listed in enough detail to rebuild.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 2+6 device does not support the abstract's n = 4, 5, 6 statement (C-02)

The abstract states spin-polarized SC and high Chern insulators in 2+n with n = 4, 5, 6. The paper's own table lists only "AHE" for 2+6; ED Fig. 9e shows ρxy of about 4.5 kΩ with ρxx of about 6 kΩ. The three 2+6 states keep about 30, 75 and 135 Ω at base temperature (ED Fig. 9f). Resolution: restrict the statement to n = 4, 5, or show a quantized C > 1 state and a zero-resistance state in 2+6.

#### I-2: Dependence of the Chern number on angle and layer number (B-05)

At matched angle (1.38° and 1.40°) the dominant state is C = 4 for n = 4 and n = 5, and n = 6 gives no Chern number, so a layer dependence is not shown. The angle dependence compares one device per angle, while C already switches between 3 and 4 with D in the 1.38° device; an independent group reports the same switching in one 2+4 device at 1.21° [C-002]. The paper's model, rebuilt here, gives C = 4 at 1.2° for smaller ΔU and 3 for larger (at positive ΔU, see A-01; calculation, this review). What stands: tunable high-C states in 2+4 and 2+5. Resolution: C against D for several devices per n at matched angle.

#### I-3: Spin polarization of the superconductivity is not measured (D-06)

The evidence is (i) field-induced or field-enhanced states beyond the Pauli estimate and (ii) growth with B∥ of the region next to which they sit. Both come from the same transport data; the paper reports that fermiology was not possible. Other causes of Pauli violation exist [C-006], and the paper itself excludes SCL A3 and B7 from triplet pairing. What stands: many states are hard to reconcile with Pauli-limited singlet pairing and develop next to a field-favoured phase. Resolution: degeneracy of the parent state against B∥.

#### I-4: Inhomogeneity is not excluded as a source of the finite resistance (E-05)

In ED Fig. 10e, zero-bias dV/dI on two adjacent segments is about 20 and 45 Ω, 6 and 22 Ω, and 2 and 12 Ω at three fillings (read from the panel, about ±4 Ω). The normal-state values differ by a smaller factor. Since most regions called superconducting are of the SC-like kind, this matters for how widely the word applies. Resolution: normalized residuals on several segments and current paths.

## 4. Minor and cosmetic points

- A-01: the stated model gives C = 3 (1.2°) and 4 (1.4°) at ΔU = +14 meV, not at the stated −14 meV, where |C| = 1 (calculation, this review). Check the sign or layer ordering.
- E-02: SC B3 is 160 nm in the text and Fig. 5b but plotted near 255 nm (and at |n| ≈ 7.7×10^12 cm^-2, against ≈ 4.2 from its filling) in Fig. 5c.
- E-03: no ratio in Fig. 5c reaches 100; the largest is about 70.
- C-06: SCL1 of 2+4_2 is enhanced by B∥ in extent (ED Fig. 8d,e: wider region at 1 T), but weaker at the point followed in temperature (ED Fig. 8g: about 17 Ω base against 5 Ω, lower transition).
- D-04: one state has Tc near 185 mK, above the "all below 170 mK" premise; the limit becomes about 0.345 T and nothing else changes.
- D-05: a critical field below the Pauli limit does not rule out triplet pairing.
- D-08, D-09: the van Hove and moiré-suppression mechanisms are stated without supporting data.
- C-05, C-07, C-12: incipient SC, isospin boundaries and robustness to device quality hold in narrower form.
- F-03: the Majorana route is an outlook; no coupling is shown.
- A-02, A-04: stacking images and the field-compensation procedure are not shown.
- Electron temperature: ED Fig. 5 cites about 40 mK, while data are plotted to 10–20 mK.
- Labels: ED Fig. 2m "kΩ" for Ω values; ED Fig. 2n–p "ρxx" for dV/dI; Fig. 5a "K" for mK; Fig. 5c "cm^-2" for 10^12 cm^-2; ED Fig. 8 caption "−3.39 V/nm"; p. 5 "Fig. 2e" where Fig. 1h is meant.

## 6. References

The cited C = n results [C-002, C-003], the field-induced superconductivity reports [C-005, C-006, C-007], the anomalous-metal comparison [C-008], the weak-coupling and surface-carrier work [C-009], the puddle-radius argument [C-004] and the earlier 2+4 report [C-001] support their use; [C-006] does so in part (no weak-coupling coherence-length statement found). The model reference [C-010] gives the framework; it writes the interlayer matrix for the opposite stacking chirality, which does not change |C|. The cited parameter source [C-011] gives hopping energies that reproduce vF and t1 and, approximately, v3 and v4; the moiré couplings w0 and w1 were not found in its preprint. Sources were read as arXiv versions. The published form of [C-001] carries an Author Correction (December 2026) that could not be opened.

## 7. Methods

Transport identification of the Chern states is sound, with hysteresis and Středa analysis. Identification of superconductivity is sound where resistance reaches zero and incomplete elsewhere. The in-plane-field analysis lacks a documented compensation procedure and an orbital-depairing estimate (with d ≈ 2 nm and ξ ≈ 150 nm, Φ0/2πξd ≈ 1 T, an order-of-magnitude figure from this review). Fits lack stated smoothing parameters. The model is specified well enough to rebuild. Data and code are available only on request; the supplementary figures referred to are not posted.

## 8. What would settle the open questions

1. Degeneracy or spin polarization of the parent states against B∥ (I-3).
2. Residual and normal resistance per segment for each SC-like state (I-4).
3. C against D for several devices at each n and matched θ (I-2).
4. A statement restricted to n = 4, 5, or new 2+6 data (I-1).
5. A table of Tc, B⊥c(0), ξ and n per state; the model code.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: angle- and layer-dependent HCIs with tunable C | established in part |
| B-07: fractional state survives B∥ | established |
| C-01: HCIs and SC coexist in one device | established |
| D-01: SC suppressed, enhanced and induced by B∥ | established |
| D-02: consistent with spin-triplet pairing | established |
| D-06: the SC is spin-polarized | established in part |
| F-02: a unified platform for SC and HCIs | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Model Chern numbers at ΔU = −14 meV | 2 | Partially Supported | Minor | Medium |
| A-02 | Stacking verification | 1 | Cannot Evaluate | Minor | High |
| A-03 | Calibration of filling and twist angle | 1 | Supported | — | Medium |
| A-04 | Compensation of in-plane field misalignment | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | 2+4_1 Chern insulators at ν = 1 | 2 | Supported | — | High |
| B-02 | 2+4_2 shows C = 3 | 2 | Supported | — | High |
| B-03 | 99% quantization | 1 | Supported | — | High |
| B-04 | Zero-field C = 4 in 2+5 | 2 | Supported | — | High |
| B-05 | Angle- and layer-dependent Chern numbers | 2 | Partially Supported | Major | Medium |
| B-06 | Departure from C = n | 2 | Supported | — | High |
| B-07 | Fractional state at B∥ | 2 | Supported | — | Medium |
| C-01 | HCIs and SC in one device | 2 | Supported | — | High |
| C-02 | Coexistence claimed for n = 4, 5 and 6 | 3 | Contradicted | Major | Medium |
| C-03 | SCL1 is superconducting in nature | 2 | Supported | — | Medium |
| C-04 | Zero-resistance states | 2 | Supported | — | High |
| C-05 | Incipient SC in SCL3 and SCL4 | 2 | Partially Supported | Minor | Medium |
| C-06 | SCL1 of 2+4_2 enhanced by B∥ | 2 | Partially Supported | Minor | Medium |
| C-07 | SC on isospin phase boundaries | 2 | Partially Supported | Minor | Medium |
| C-08 | Surface-state origin | 2 | Supported | — | Medium |
| C-09 | BKT temperature of SCL A2 | 2 | Supported | — | Medium |
| C-10 | Field evolution near SCL A3 | 2 | Supported | — | High |
| C-11 | SC-like river in 2+6 | 2 | Supported | — | High |
| C-12 | Robustness to device quality and n | 2 | Partially Supported | Minor | Medium |
| D-01 | Three kinds of B∥ response | 2 | Supported | — | High |
| D-02 | Consistency with spin-triplet pairing | 2 | Supported | — | Medium |
| D-03 | Persistence beyond the Pauli limit | 2 | Supported | — | High |
| D-04 | Pauli limit estimate | 1 | Partially Supported | Minor | High |
| D-05 | A3 and B7 cannot be triplet | 2 | Unsupported | Minor | High |
| D-06 | The SC is spin-polarized | 3 | Partially Supported | Major | Medium |
| D-07 | SC tied to a spin-polarized background | 2 | Supported | — | Medium |
| D-08 | Van Hove origin | 2 | Unsupported | Minor | High |
| D-09 | Role of the moiré | 2 | Unsupported | Minor | High |
| E-01 | TBKT of SCL1 | 2 | Supported | — | Medium |
| E-02 | Coherence length of SC B3 | 2 | Contradicted | Minor | High |
| E-03 | Two orders of magnitude | 1 | Contradicted | Minor | High |
| E-04 | Weak-coupling pairing | 2 | Supported | — | Medium |
| E-05 | Finite resistance is not inhomogeneity | 2 | Unsupported | Major | Medium |
| E-06 | No moiré-scale granular network | 2 | Supported | — | Medium |
| F-01 | Priority | 2 | Supported | — | Low |
| F-02 | A platform for SC and HCIs | 2 | Supported | — | Medium |
| F-03 | Route to Majorana channels | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Fractional high-Chern insulator in twisted rhombohedral graphene, Nature 655, 892 (2026) | full_text | confirmed |
| C-002 | Chen et al., Layer-engineered quantum anomalous Hall effect in twisted rhombohedral graphene, Nat. Mater. (2026) | full_text | confirmed |
| C-003 | Wang et al., High-Chern-number orbital magnetism in twisted rhombohedral graphene, Nat. Mater. (2026) | full_text | confirmed |
| C-004 | Kapitulnik, Kivelson and Spivak, Anomalous metals: failed superconductors, Rev. Mod. Phys. 91, 011002 (2019) | full_text | confirmed |
| C-005 | Seo et al., Family of magnetic field-boosted superconductors in rhombohedral graphene, Nature (2026) | full_text | confirmed |
| C-006 | Kumar et al., Pervasive spin-triplet superconductivity in rhombohedral graphene (2025) | full_text | confirmed |
| C-007 | Zhou et al., Isospin magnetism and spin-polarized superconductivity in Bernal bilayer graphene, Science 375, 774 (2022) | full_text | confirmed |
| C-008 | Okounkova et al., Anomalous metal and superconducting phases in rhombohedral graphene (2026) | full_text | confirmed |
| C-009 | Kumar et al., Superconductivity from dual-surface carriers in rhombohedral graphene, Nat. Phys. (2026) | full_text | confirmed |
| C-010 | Herzog-Arbeitman et al., Moiré fractional Chern insulators II, Phys. Rev. B 109, 205122 (2024) | full_text | confirmed |
| C-011 | Zhang et al., Moiré enhanced flat band in rhombohedral graphene, Nat. Mater. 25, 566 (2026) | full_text | corrected |
| C-012 | Fukui, Hatsugai and Suzuki, Chern numbers in discretized Brillouin zone, J. Phys. Soc. Jpn. 74, 1674 (2005) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. 1, 3, 4, 5 and source data were not available.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- Sources were read as arXiv versions, not as published.
- [C-001] shares authors with this paper and is not independent support. Its published version has an Author Correction (doi:10.1038/s41586-026-11410-w) that could not be opened.
- The Chern-number check uses this review's own implementation; the authors' code was not available.
- Priority was checked only by web search.
- References without DOI or arXiv identifier that no claim leans on were not checked.
- The abstract on the arXiv page was not compared word for word with the PDF.
