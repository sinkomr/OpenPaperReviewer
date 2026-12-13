# Review of "A Negative-U Double Quantum Dot in a LaAlO3/SrTiO3 Membrane on Silicon"

| | |
|---|---|
| Paper | arXiv:2611.27428, v1 (20 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial

## 1. Summary

The paper reports that local gates control LAO/STO membranes transferred onto silicon, and that one dual-gated constriction hosts a double quantum dot (DQD) with attractive on-site interaction (U < 0), described by an attractive two-site Hubbard model with |U| = 35 ± 8 µeV, t = 80 ± 10 µeV and negligible interdot interaction W and spin-orbit tunnelling tSO. The device-level observations hold: local gating, Coulomb blockade, two coupled dots with avoided crossings, and the field-induced splitting that marks negative-U pairing in LAO/STO (A-06, B-04, B-06, C-03, C-09). The quantitative part is weaker than presented. The pairing-field estimates in Fig. S5 scatter from below zero to 2 T, far beyond their error bars, and the second dot gives 1-2 T, so |U| = 35 ± 8 µeV for both dots is not established (C-04, C-05). W and tSO are set to zero after an analysis that the paper's own S7 says cannot bound them at a linewidth (~100 µeV) three times |U| (D-03, D-04, D-07). The conclusion's claim of the first DQD in an oxide host is contradicted by an earlier ZnO DQD report (F-01, Critical as a headline novelty statement that does not stand as written; the other headline claims do not depend on it). The single most important reason the quantitative headline narrows: the parameter set that defines the "attractive two-site Hubbard" description is fixed partly by assumption rather than by measurement.

**In plain language.** The authors put a thin oxide crystal on silicon, added tiny gates, and found two small "islands" where electrons appear to enter in pairs rather than one at a time. That part of the result is well supported for the single device shown. The numbers they give for how strongly the electrons pair, and their claim that the two islands barely repel each other, are less certain than stated, because the measured lines are too broad to resolve those effects. They are also not the first to make a double quantum dot in an oxide; a zinc-oxide device was reported earlier.

## 2. What the paper establishes

- **Local gating of transferred membranes** (A-03, A-04, A-05, A-06): single top gates as narrow as 100 nm pinch off the 2DEG at room temperature, with weak back-gate influence, in two devices; at 20 mK two local gates confine transport to a constriction.
- **A coupled double dot** (B-01, B-02, B-04, B-06): Coulomb diamonds, two families of resonances with distinct lever-arm ratios, and avoided crossings forming a honeycomb, including the (1,1) cell at 3 T.
- **Negative-U signatures** (C-01, C-02, C-03, C-09): resonances unsplit at low field that split linearly above a positive averaged pairing field, doubled diamonds at 3 T, and 2e charge steps at zero field becoming 1e steps at high field, consistent with prior LAO/STO negative-U dots [C-001, C-002] and with negative-U centres in membranes [C-003]. Persistence at B⊥ = 200 mT and 300 mK (C-07 in part, C-08).
- **Model statements** that follow from the stated parameters (E-02, D-06): the half-filled two-site Hubbard ground state at U/t ≈ −0.44 has paired weight ≈ 0.55; lSO ≳ 20 nm for αR ≲ 30 meV Å.
- **Methods done well:** the Supplementary Information shows per-gate-voltage lever arms, BP and g (Fig. S5), a back-gate series (Fig. S2), additional bias cuts (Fig. S3), a linewidth analysis that states its own limitation (S7), and full simulation parameters (Table III). The paper also states that no quantitative bound on W or tSO can be placed. The comparison of conventional and negative-U DQD regimes (Fig. 4c, Table II) is a clear framing, and the regime of strong hybridization (E-04, qualitatively) is robust to the uncertainty in |U|.
- **Priority for negative-U DQDs** (F-02): no earlier DQD with on-site U < 0 was found in this run's search (Low confidence). Pairing survives spalling (F-04), confirming Ref. 25.

## 3. Main problems

### 3.1 Critical

**"First DQD in an oxide host" (F-01).** The Discussion states that the device "represents the first DQD realized in an oxide host", and the Conclusion lists "a DQD formed in an oxide material" among "two features that have not been reported before". Gate-defined DQDs in a (Mg,Zn)O/ZnO oxide heterostructure were reported in January 2025 (Noro et al., arXiv:2501.04949; Phys. Rev. Applied 26, 014065 (2026)) [C-005, full text: "Two distinct slopes in the charge transition lines indicate the formation of double quantum dots."], and are not cited. The finding is Critical only in the rubric's sense that this headline novelty statement does not stand as written; it does not affect the physics claims (B-06, C-03) or the separate negative-U priority claim (F-02). A narrower claim, first DQD in a complex-oxide (LAO/STO) system or in a transferred membrane, was not contradicted by anything found, but the paper does not establish it either. Resolution: cite the ZnO work and restrict the claim.

### 3.2 Major

**Pairing field and |U| (C-04, C-05; affects E-04, D-07).** The paper states that BP = 0.4 ± 0.1 T and g = 1.5 ± 0.1 "do not vary … between the two QDs" within fitting uncertainties. Fig. S5b,c show otherwise: the QD2 resonance gives BP ≈ 2.05, 1.9 and 1.1 ± 0.2 T, about ten QD1 estimates are negative (down to −0.87 ± 0.2 T), and many points lie several error bars from the mean. The error-weighted average therefore understates the uncertainty, and a single |U| = 35 ± 8 µeV for both dots is not supported; the QD2 values imply |U| ≈ 95-178 µeV. Lever-arm differences of 20-25% between the two S5 methods are also not propagated (Topic 2). Resolution: per-dot BP, g and |U| with scatter-based uncertainties and stated fit ranges.

**W and tSO are assumed, not extracted (D-03, D-04, D-07; affects D-05, E-03, F-05).** The abstract says the paper extracts "intradot and interdot interactions … and spin-orbit-assisted tunnel coupling", and the conclusion calls W and tSO "negligible". The argument is the absence of a resolved splitting at the (0,2)-(1,1) point, but S7 concludes "no meaningful upper bound on the splitting ∆02−11 can be extracted" and "a small anticrossing gap cannot be excluded", and the main text says the data "do not permit a quantitative upper bound". The linewidths (HWHM 68-167 µeV, Table I) are 2-5 times |U|. A W of order |U| would change the pair-vs-(1,1) energetics on which the "pair dominated" picture rests. The conventional range W/U = 0.2-0.8 (|W| ≈ 7-28 µeV here) is not distinguishable from W = 0 (D-05). Resolution: a quantitative bound on |W| and tSO, or wording that they are unresolved at the ~100 µeV linewidth.

**Model agreement is qualitative (E-01).** The simulations reproduce the topology and field evolution of the stability diagrams, but linewidths and amplitudes are not modelled, the parameters come from the same data, W = tSO = 0 are fixed, and with t = 80 µeV the model's own formula gives a zero-field gap Δ02−20 ≈ 144 µeV against the measured 109 µeV (S5). "Excellent agreement" is not shown quantitatively. Resolution: overlays with residuals and a fit with W and per-dot U free.

**Platform claim from one device (F-03).** "These findings establish oxide membranes as hosts for DQDs" rests on one disorder-formed DQD in one device; the number of dual-gate devices measured is not stated, and the conclusion itself notes that deterministic definition remains to be shown (Topic 1).

## 4. Minor and cosmetic points

- B-07 (Contradicted, Minor): "QD1 is tuned approximately equally by both gates" conflicts with α12/α11 ≈ 3.7 (S5); B-08, which builds the dot geometry on it, is therefore Unsupported.
- B-05 (Unsupported, Minor): "serially coupled DQD" is not shown; conductance along the full transition lines, and a model that allows each dot to couple to each lead (S9), point to parallel or mixed coupling [C-004].
- B-03 (Partially Supported, Minor): the dots are disorder-formed, but intrinsic negative-U centres reported in the same membranes (Ref. 25 [C-003]) are an undistinguished alternative to the proposed potential-fluctuation mechanism.
- D-02 (Partially Supported, Minor): the three t estimates (83 ± 1, 89 ± 1, 63 ± 2 µeV) disagree well beyond their errors; the adopted 80 ± 10 µeV does not cover them and omits lever-arm systematics.
- E-03 (Partially Supported, Minor): "dominated by … localized electron pairs" overstates a model paired weight of ≈ 0.55 against 0.50 at U = 0; the Discussion itself says the state is "neither a localized electron pair nor a conventional singly occupied DQD state".
- E-04 (Partially Supported, Minor): |U|/t = 0.4 ± 0.1 inherits C-05; the qualitative regime (|U|/t ≲ 2, strongly hybridized) holds.
- C-07 (Partially Supported, Minor): Tc ≈ 220 mK and B⊥c ≈ 150 mT are quoted in S4 without data or citation, and the temperature evidence is a single 300 mK trace; S4 gives "B⊥ = 200" without a unit.
- D-05 (Partially Supported, Minor) and F-05 (Partially Supported, Minor): follow from D-04.
- E-06 (Contradicted, Cosmetic): Table II's GaAs row gives U = 0.5 meV, t = 10-22 µeV and U/t = 10-20; the first two give 23-50.
- Methods describe 4D-STEM analysis, but no 4D-STEM result is shown (A-02).
- Measurement details (lock-in excitation, electron temperature, series resistance, gate leakage, sweep hysteresis) are not stated (Topic 6).
- Ref. 57 lacks volume and pages.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- Ref. 19, Cheng et al. 2015 (abstract only) [C-001]: supports pairing with a field-induced bifurcation in LAO/STO SETs; BP there is 1-4 T.
- Ref. 21, Prawiroatmodjo et al. 2017 (full text) [C-002]: supports negative-U QDs in gated LAO/STO with g = 1.5; it measured |U| directly as a zero-field pairing gap, a check not reported here.
- Ref. 25, Meucci et al. 2026 (abstract) [C-003]: supports negative U in freestanding membranes, and reports intrinsic centres that offer an alternative origin for the dots.
- Ref. 37, van der Wiel et al. 2002 (full text, arXiv) [C-004]: supports use as DQD background; benchmark for B-05.
- Not cited: Noro et al. 2025 (full text) [C-005] contradicts F-01 as worded.
- QmeQ (Ref. 36, abstract) [C-006] and Das Sarma et al. (Ref. 40, abstract) [C-007] were read as method benchmarks. Refs. 28 and 51, and the literature values in Table II (Refs. 38-46), were not opened beyond bibliographic records; statements resting on them (C-08, D-06, E-05) are marked accordingly.

## 7. Methods

- Devices and replication (Topic 1): one DQD device; yield not stated.
- Lever arms (Topic 2): two methods disagree by 20-25%; not propagated.
- BP and g extraction (Topic 3): scatter far beyond error bars hidden by error-weighted averaging; the per-point disclosure in Fig. S5 is good practice.
- Resolution (Topic 4): linewidths 2-5 × |U|; S7 is candid but the main text overstates.
- Simulation (Topic 5): appropriate Pauli master equation; comparison visual; lead coupling unstated.
- Measurement configuration (Topic 6): excitation, electron temperature and series resistance not stated.
- Availability (Topic 7): no data or fit scripts; simulation parameters complete.

## 8. What would settle the open questions

The smallest set that resolves the Critical finding is item 4 (a citation and a reworded claim). Most decisive for the physics first:

1. Per-dot BP, g and |U| with scatter-based uncertainties and stated fit ranges, and a zero-field finite-bias pairing gap if resolvable (C-04, C-05, E-04).
2. A quantitative upper bound on |W| and tSO (lineshape model at the (0,2)-(1,1) point, or finite-bias spectroscopy there), or rewording to "not resolved" (D-03, D-04, D-07, E-03).
3. A joint fit of the zero-field and high-field diagrams with W free and lever-arm uncertainty propagated, with residuals against the simulation (D-02, E-01).
4. Citing the ZnO DQD work and restricting the priority claim (F-01; resolves the Critical finding).
5. The number of dual-gate devices measured, and a second DQD device or cooldown (F-03, B-03).
6. The dot-lead coupling configuration used in the model (B-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: local electrostatic control of transferred membranes | established |
| B-04: honeycomb charge-stability diagram | established |
| B-06: oxide DQD in the U < 0 regime | established |
| C-03: consistent with negative-U physics in LAO/STO QDs | established |
| C-05: |U| = 35 ± 8 µeV | established in part |
| C-09: paired ground state at low field, odd states above BP | established |
| D-04: W and tSO negligible | established in part |
| D-07: extraction of U, W, t and tSO | established in part |
| E-01: spectra reproduced by attractive two-site Hubbard model | established in part |
| F-01: first DQD in an oxide host | contradicted |
| F-02: first DQD in the negative-U regime | established |
| F-03: oxide membranes established as DQD hosts | established in part |
| F-04: pairing survives membrane spalling | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Membranes by spalling | 1 | Supported | none | High |
| A-02 | Interface quality by HAADF-STEM | 1 | Supported | none | Medium |
| A-03 | RT pinch-off with local gate | 1 | Supported | none | High |
| A-04 | Small back-gate effect | 1 | Supported | none | High |
| A-05 | Weaker back-gate coupling, geometry | 1 | Supported | none | Medium |
| A-06 | Local electrostatic control | 2 | Supported | none | High |
| B-01 | Coulomb blockade from diamonds | 1 | Supported | none | High |
| B-02 | Two peak families, two dots | 2 | Supported | none | Medium |
| B-03 | Dots from potential fluctuations | 2 | Partially Supported | Minor | Medium |
| B-04 | Avoided crossings, honeycomb | 2 | Supported | none | High |
| B-05 | Serially coupled DQD | 2 | Unsupported | Minor | Medium |
| B-06 | Oxide DQD with U < 0 | 2 | Supported | none | Medium |
| B-07 | QD1 tuned equally by both gates | 1 | Contradicted | Minor | High |
| B-08 | Dot geometry from lever arms | 1 | Unsupported | Minor | High |
| C-01 | Bifurcation above BP, linear splitting | 1 | Supported | none | High |
| C-02 | Doubled diamonds above BP | 1 | Supported | none | High |
| C-03 | Consistent with negative-U LAO/STO QDs | 2 | Supported | none | Medium |
| C-04 | BP, g uniform across resonances and dots | 2 | Contradicted | Major | High |
| C-05 | |U| = 35 ± 8 µeV | 2 | Partially Supported | Major | Medium |
| C-06 | Eadd = 350 ± 50 µeV | 1 | Supported | none | Medium |
| C-07 | Pairing above Tc and Bc | 2 | Partially Supported | Minor | Medium |
| C-08 | B⊥ = 200 mT suppresses SC, keeps U < 0 | 1 | Supported | none | Low |
| C-09 | Paired ground state; odd states above BP | 2 | Supported | none | Medium |
| D-01 | t from high-field crossings (W = tSO = 0) | 2 | Supported | none | Medium |
| D-02 | Adopted t = 80 ± 10 µeV | 2 | Partially Supported | Minor | High |
| D-03 | W > 0 ruled out | 2 | Partially Supported | Major | High |
| D-04 | W and tSO negligible | 2 | Partially Supported | Major | High |
| D-05 | W = 0 vs W/U = 0.2-0.8 | 2 | Partially Supported | Minor | High |
| D-06 | lSO ≳ 20 nm | 1 | Supported | none | Medium |
| D-07 | Extraction of U, W, t, tSO | 2 | Partially Supported | Major | High |
| E-01 | Spectra reproduced by model | 2 | Partially Supported | Major | Medium |
| E-02 | Paired weight exceeds (1,1) in model | 2 | Supported | none | High |
| E-03 | Ground state dominated by pairs | 2 | Partially Supported | Minor | High |
| E-04 | |U|/t ≈ 0.4 ± 0.1, hybridized | 2 | Partially Supported | Minor | Medium |
| E-05 | Conventional DQDs U/t ≳ 5-10 | 1 | Supported | none | Medium |
| E-06 | Table II GaAs row | 1 | Contradicted | Cosmetic | Medium |
| F-01 | First DQD in an oxide host | 3 | Contradicted | Critical | High |
| F-02 | First negative-U DQD | 3 | Supported | none | Low |
| F-03 | Membranes established as DQD hosts | 2 | Partially Supported | Major | Medium |
| F-04 | Pairing survives spalling | 2 | Supported | none | Medium |
| F-05 | DQDs quantitatively characterized | 2 | Partially Supported | Minor | High |
| F-06 | Intrinsic discrete paired spectrum | 2 | Supported | none | Medium |

Counts: 23 Supported, 13 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate (42 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cheng et al., Nature 521, 196 (2015) | abstract | confirmed |
| C-002 | Prawiroatmodjo et al., Nat. Commun. 8, 395 (2017) | full_text | confirmed |
| C-003 | Meucci et al., arXiv:2601.13366 (2026) | abstract | confirmed |
| C-004 | van der Wiel et al., Rev. Mod. Phys. 75, 1 (2002) | full_text | confirmed |
| C-005 | Noro et al., arXiv:2501.04949; Phys. Rev. Applied 26, 014065 (2026) | full_text | confirmed |
| C-006 | Kiršanskas et al., QmeQ 1.0, Comput. Phys. Commun. 221, 317 (2017) | abstract | confirmed |
| C-007 | Das Sarma et al., Phys. Rev. B 83, 235314 (2011) | abstract | confirmed |
| C-008 | Biswas et al., arXiv:2611.36901 (2026) | abstract | confirmed |
| C-009 | Erlandsen et al., Nano Lett. 22, 4758 (2022) (paper's Ref. 28) | none | unverified |
| C-010 | Vaz et al., Phys. Rev. Materials 4, 071001 (2020) (paper's Ref. 51) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Information S1-S10 was in the PDF and read; no data files or code were available, so the fits behind Fig. S5 and Table I could not be redone. Values read from Fig. S5 are read from the plotted points.
- Ref. 19 was read at abstract level only (subscription); Ref. 25 at abstract level. Refs. 28 and 51 and the Table II literature (Refs. 38-46) were not opened beyond records.
- The priority searches for F-01 and F-02 were short web searches; F-02 is marked Low confidence for that reason.
- The run was interrupted by a usage limit after Phase 0 and resumed in the same context (see 07_verification.md).
- No sub-agents were used: the tool provided none, and Phase 7 was done in the same context.
