# Review of "Field-induced incipient spin-density phase stabilized inside the nematic phase of FeSe1−xSx"

| | |
|---|---|
| Paper | arXiv:2609.28446, v1 (submitted 23 Sep 2026) |
| Notices on the paper | none found on the arXiv listing (read 2026-12-19); no published version exists |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material (Figs. S1–S13, Table S1) was not supplied and could not be found; every claim whose evidence is only there is marked accordingly (Appendix C).

## 1. Summary

The paper reports a resistivity upturn below ≈ 10 K in nematic FeSe1−xSx (x ∼ 0.13, 0.17) once fields above 5 T suppress superconductivity, a tunnel-diode-oscillator maximum, a weak plateau in torque and a slow quantum oscillation, and reads them as an incipient, field-induced spin-density wave (SDW) that resembles one in FeSe0.96S0.04 under pressure. The upturn is plain in the figures and the comparison with the pressure sample is a fair qualitative observation. What is not shown is that it is an SDW: no probe of magnetism is used on any ambient-pressure sample, the TDO feature is a resistive response by the paper's own account, the torque anomaly is a ≈ 0.3 % plateau at one field, and the same group's earlier papers give the slow oscillation a normal-state, band-structure origin. The central reason for the verdicts is that the evidence is compatible with an SDW and with other upturn mechanisms and does not discriminate between them.

**In plain language.** In an iron-based superconductor, the authors find that the electrical resistance of some samples rises again at low temperature when a magnetic field has switched off the superconductivity. They suggest that this is a weak magnetic order, like one seen in the same material under pressure. The rise itself is well shown, but the measurements do not directly detect magnetism, and other, non-magnetic explanations have not been ruled out.

## 2. What the paper establishes

- **The upturn (B-01, B-03).** In S1 (x ∼ 0.13) and S2 (x ∼ 0.17) the resistivity has a minimum near 10 K and rises by ≈ 30–55 % on cooling at 16 T, and in S2 by ≈ 70 µΩcm between ≈ 15 K and ≈ 2 K at 60 T (Fig. 2a–c). The position of the minimum depends only weakly on field (B-02, Fig. 4b).
- **A contactless confirmation (C-01).** A TDO maximum near 9.6 K at 12–15 T in a third crystal (x ∼ 0.13) shows that the feature is a property of the bulk and not of the contacts (Fig. 2e).
- **The pressure sample (E-02, E-08).** In FeSe0.96S0.04 at 10.5–12 kbar the upturn is present in zero field at ≈ 16 K, hardly moves with field (≈ 0.04 K/T), and the TDO maximum is at ≈ 17 K (Fig. 3, 4c). The magnetoresistance maximum is ≈ 4 against ≈ 2.2–2.5 at ambient pressure (E-03).
- **Background that holds (D-02, G-01, G-03).** A dominant slow oscillation is known in the nematic phase [38, 39]; no magnetic order is found in FeSe1−xSx at ambient pressure [35]; fields induce static AF order in La2−xSrxCuO4 [45].
- **Methods done well.** Four-probe Hall-bar transport with both field polarities, contactless TDO as a second technique on a separate crystal, an absolute calibration route for the torque from the sample weight, a tin pressure gauge, and a reduced-temperature comparison (Fig. 4b, c) between the two tuning parameters (Topics 1, 3, 4, 6, 7). These make the observation reliable as an observation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No direct evidence of magnetism; the upturn, the TDO and the torque do not discriminate an SDW from other mechanisms (F-01, C-02)

*What is wrong.* The headline "evidence for an incipient SDW phase" (F-01) rests on three features. (a) The upturn is a +30–55 % crossover; its onset coincides with the zero-field Tc (TMI/Ts ≈ 0.22–0.26 as H → 0 against Tc(0)/Ts ≈ 0.21–0.25, Fig. 4b) and falls slightly with field, so "field-induced" cannot be told from "revealed when superconductivity is suppressed" (F-07). (b) The TDO maximum is, by the paper's own reading, a skin-depth (resistivity) effect on a different crystal (C-01, C-02), so it is a second look at the same resistivity and not independent evidence of order. (c) The torque anomaly is a plateau of ≈ 0.3 % in A2 at one field on a crystal without transport data (C-03); a paramagnetic susceptibility anisotropy would do the same (C-05, Minor: the paper itself calls the anomaly weak and "consistent with" an incipient order). No neutron, µSR, NMR, magnetisation or Hall measurement is shown. The paper's earlier work [27] (C-002) lists weak localisation, Kondo scattering, magnetic freezing and short-range order as other mechanisms for upturns and says that direct ordered moments in FeSe have been detected only by local probes under pressure; [25] shows the simple Kohler scaling fails in this family (C-001), which narrows but does not remove the orbital-magnetoresistance alternative. None of the alternatives is tested.

*Evidence.* Fig. 2a–f, 4b; p. 3–4; C-001, C-002, C-003.

*What would resolve it.* A magnetic probe on the S2 crystal above 5 T; a Kohler-type scaling and current dependence on the same crystals; torque at several fields on a crystal whose transport is also measured.

#### I-2: The slow quantum oscillation does not show reconstruction, and does not equate the two ground states (D-01, E-06)

*What is wrong.* The slow oscillation (F ∼ 83 T, ambient; ∼ 70 T, 11.5 kbar) is called a "reconstructed Fermi surface" and "a similar electronic ground state". The paper itself says it is "consistent with previous studies reporting ... dominant slow oscillations in the nematic B phase" [38, 39] (p. 2). Both sources give it a normal-state origin: [39] (C-004) attributes the dominant slow oscillation to a Lifshitz transition in FeSe0.89S0.11, where magnetic order is expected only above 40 kbar, and [38] (C-007) assigns it to a small band or the inner hole band at Z and contrasts it with the reconstructed Fermi surface in FeSe under pressure. In FeSe at ambient pressure a small α orbit (≈ 0.2 % of the one-iron zone, ≈ 0.14 kT, m* ≈ 4.4 me) exists without SDW [44] (C-005), a different value from the 83 T, 1.5 me oscillation here. The oscillation is seen below 6 K only, so it is not followed across TMI; the windows hold ≈ 2.9 and ≈ 1.8 periods (frequency resolution ≈ 28 and ≈ 39 T), so 83 and 70 T are not distinguishable.

*Evidence.* p. 2, 4, 6; Fig. 2d, 3c; B-04, E-04; C-004, C-005, C-007.

*What would resolve it.* The same orbit followed above and below TMI or between a sample with and one without the upturn, with the windows and fits shown, and a comparison with the band structure of the nematic phase.

#### I-3: The comparison with FeSe0.96S0.04 under pressure shows resemblance, not a demonstration (F-02)

*What is wrong.* The pressure case is itself identified by resistivity: [27] calls it a suggestion (C-002) and [35] reads Tm from a kink in mostly c-axis resistance, noting that the anomaly "is less pronounced in the in-plane resistance" (C-003). Within the paper the two systems differ in the zero-field upturn (present against absent), ∆m (factor ≈ 10), TMI/Ts (≈ 0.47 against ≈ 0.2–0.26) and dTMI/dH (≈ 0.04 against ≈ 0.08–0.10 K/T). Two systems that resemble each other, in each of which the SDW is inferred from resistivity, do not demonstrate an SDW in either.

*Evidence.* Fig. 3, 4b, c; p. 4–6; C-002, C-003.

*What would resolve it.* A magnetic probe in both systems, or the full measurement set on one sample tuned continuously between them.

#### I-4: The energy-scale argument does not establish an SDW, and its precedent does not contain the law (E-11)

*What is wrong.* "The reduced energy scales establish the incipient nature of the SDW" rests on ∆m ≈ 0.2–0.5 meV (≈ 2.3–5.8 K), from a supplementary fit not supplied and over a range of a few kelvin comparable to Tc, on a +30–55 % rise. An activation energy does not identify a gap of magnetic origin. The H^0.5 law is attributed to La2−xSrxCuO4 [45]; the source reports a neutron ordered moment fitted with M²(H/Hc2)ln(Hc2/H), not an activation energy or an H^0.5 law (E-10; C-006).

*Evidence.* p. 5; Suppl. Fig. S13 (not supplied); C-002, C-006.

*What would resolve it.* The activation law shown over a decade of resistivity with the fit range, a source for the H^0.5 law, and a magnetic probe.

#### I-5: The nematicity extrapolation goes beyond the data (F-03)

*What is wrong.* "by weakening nematicity, the SDW orders are stabilised" (F-03) rests on three states (Ts ≈ 52, 40 and 34 K); P1 and S2 have similar Ts (33.6 and 39.5 K) but differ strongly in the strength of the feature, so Ts is not what sets it in the paper's data. The abstract clause "which promotes dominant superconducting pairing mechanism" (F-04, Minor) has no data behind it; the paper hedges it in the Discussion ("can contribute", p. 7), and no conclusion depends on it, but the abstract does not hedge it.

*Evidence.* p. 2, 4–7; Fig. 3a, 4b, 4c; C-003.

*What would resolve it.* A series in x and p at fixed Ts, with the same measurements (and, for F-04, measurements of the gap or the spin fluctuations as a function of the feature).

## 4. Minor and cosmetic points

- A-01, A-02, A-03: composition x is inferred from Ts with no uncertainty; RRR > 16 and the full sample range rest on unsupplied figures; the sample lists differ between places (0.11–0.17(5) in captions, 0.13–0.175 in Fig. 2, S3 never mentioned).
- A-04, A-05: the 32.7 µΩcm offset (twice the residual resistivity) has no stated origin; Fig. 2c and 2b differ by ≈ 11 µΩcm at 60 K; the interpolation error of < 0.1 K is not credible for isotherms spaced ≈ 5 K.
- B-02: the ≈ 1 K shift of TMI over 11 T is at the level of the 0.5 K systematic error.
- C-03, C-04, C-05: the torque "local maximum" is a plateau within ≈ 0.3 %; "well below 0.035" is 81–87 % of it; the plateau cannot be told from a paramagnetic anisotropy (C-05 is Unsupported but Minor, since the paper hedges it as "consistent with" and "weak").
- E-03: "four-fold" compares maxima at different temperatures; at TMI the ratio is ≈ 1.4.
- E-07: the anomaly whose slope is quoted is not named. Fig. 4b gives ≈ 0.10 K/T for TMI (the text, p. 2, says ≈ 0.09), ≈ 0.36 K/T for T*ρ (S1) and ≈ 0.73 K/T for the Tc line (S1); the quoted 0.22 K/T matches none, while "twice as fast" holds for T*ρ (ratio ≈ 2.0). The units are dT/dH, not dH/dT.
- E-10: [45] does not contain the H^0.5 law.
- F-04: the abstract states that the SDW "promotes dominant superconducting pairing"; no data bear on it and no conclusion depends on it (hedged in the Discussion, p. 7).
- D-03, F-05, F-06, F-07, G-02: the "gaps below 1 meV" are an activation energy; hedged implications; "close similarities" overstates; "field-induced" against "field-revealed"; [35] uses kinks in c-axis resistance.
- Cosmetic: "inset of Figure 1(f)" should read 2(f); "nematic A/B ... Fig. 1(b)" should read 1(a); "longitudinal magnetoresistance" is used for H ∥ c with in-plane current (a transverse geometry); the abstract's "sharp upturns", "once superconductivity is quenched" (16 T does not fully suppress it at the lowest T) and "suddenly" overstate a crossover; references [40] and [67] are the same paper; dHc2/dT should be dTc/dH; P3 is "x = 0.04" in the text and "x ∼ 0.04" in the caption.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Seven references were read in full (arXiv versions): [25] supports its use (nematic A/B; Kohler's rule); [27] supports in part (the SDW assignment is a suggestion, other mechanisms are listed); [35] supports in part (kinks in mostly c-axis resistance); [38] (preprint version) and [39] support the existence of the slow oscillation but give it a band-structure origin; [44] supports in part (reconstruction in FeSe across the AFM onset with fewer than two periods); [45] does not support the H^0.5 statement and supports the cuprate statement. The journal records of all seven were confirmed in Phase 7 (Crossref and the arXiv listing). References [29], [30], [43] and [66] are recorded as unverified (records only, not opened): [29] and [30] are background for G-01, G-02 and F-03, [43] is the benchmark for the torque comparison (C-03, C-05) and [66] for the TDO reading (C-01). References [36], [41], [42], [48], [49] and the other background references were not opened; statements that lean on them are marked in the claim blocks.

## 7. Methods

Four-probe transport, contactless TDO and a pressure gauge are standard and sound as observations (Topics 1, 3, 6). The gaps are in the pulsed-field offset and slicing (Topic 2), the torque and its single field (Topic 4), the undocumented quantum-oscillation analysis (Topic 5), the unstated uncertainties on the characteristic temperatures (Topic 7), and the use of different crystals for each probe (Topic 8). Data and code are promised for the future and the supplement was missing (Topic 9).

## 8. What would settle the open questions

1. A static-magnetism probe (µSR, NMR or neutron) on S2 or equivalent crystals at fields above 5 T and below Tc(0) [I-1, I-3, I-4, I-5]. This is the smallest single set that would settle the Major findings.
2. A scaling and current-dependence test of the upturn, and TDO, torque and transport on the same crystal [I-1].
3. The slow oscillation followed across TMI or between samples with and without the upturn, with the windows, fits and a band-structure comparison [I-2].
4. The supplementary figures S1–S13 and Table S1, and the raw pulsed-field traces with the origin of the 32.7 µΩcm offset [A-02, A-04, B-04, E-04, E-09].
5. A series in x and p at fixed Ts, with TMI and ∆m with uncertainties [I-5, E-07].
6. A source for the H^0.5 law [I-4].

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: resistivity upturn at TMI above 5 T | established |
| F-01: evidence for an incipient SDW revealed up to 68 T | established in part |
| D-01: slow oscillation reveals a reconstructed Fermi surface | established in part |
| F-02: comparison demonstrates SDW by substitution and pressure | established in part |
| F-03: weakening nematicity stabilises SDW | established in part |
| E-11: reduced energy scales establish the incipient SDW | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition and Ts of S1, S2 | 1 | Partially Supported | Minor | Medium |
| A-02 | Residual resistivity and RRR | 1 | Partially Supported | Minor | Medium |
| A-03 | Samples studied, x = 0.11–0.17(5) | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Pulsed-field offset 32.7 µΩcm | 1 | Partially Supported | Minor | Medium |
| A-05 | Temperature errors 0.5 K / 0.1 K | 1 | Partially Supported | Minor | Medium |
| A-06 | Pressure from tin Tc | 1 | Supported | none | Medium |
| B-01 | Resistivity upturn at TMI above 5 T | 1 | Supported | none | High |
| B-02 | TMI shifts ≈ 1 K over 5–16 T | 2 | Partially Supported | Minor | Medium |
| B-03 | High-field upturn at 60 T | 2 | Supported | none | Medium |
| B-04 | Slow oscillation F ∼ 83 T, m* = 1.53(5) me | 2 | Cannot Evaluate | Minor | Low |
| C-01 | TDO local maximum at Tp | 1 | Supported | none | Medium |
| C-02 | TDO plus transport reflect an intrinsic order | 2 | Partially Supported | Major | Medium |
| C-03 | Torque local maximum at Tτ | 2 | Partially Supported | Minor | Medium |
| C-04 | Torque magnitude "well below 0.035" | 1 | Partially Supported | Minor | Medium |
| C-05 | Torque anomaly as incipient order | 2 | Unsupported | Minor | Medium |
| D-01 | Slow oscillation reveals a reconstructed Fermi surface | 3 | Partially Supported | Major | Medium |
| D-02 | Slow oscillations in nematic B (earlier work) | 1 | Supported | none | Medium |
| D-03 | Partial gapping, gaps below 1 meV | 2 | Unsupported | Minor | Medium |
| E-01 | Zero-field upturn in P1 defines the SDW | 2 | Partially Supported | Minor | Medium |
| E-02 | Tp mirrors TMI under pressure | 1 | Supported | none | Medium |
| E-03 | Four-fold magnetoresistance under pressure | 1 | Partially Supported | Minor | Medium |
| E-04 | Slow oscillation F ∼ 70 T under pressure | 2 | Cannot Evaluate | Minor | Low |
| E-05 | Reconstruction and carrier reduction under pressure | 2 | Partially Supported | Minor | Medium |
| E-06 | Similar slow frequencies imply a similar ground state | 3 | Unsupported | Major | Medium |
| E-07 | dHm/dT ∼ 0.22 K/T and "twice as fast" | 1 | Partially Supported | Minor | Medium |
| E-08 | dHm/dT ∼ 0.05 K/T under pressure | 1 | Supported | none | Medium |
| E-09 | ∆m ∼ 0.2–0.5 meV, ∼ H^0.5 | 2 | Cannot Evaluate | Minor | Low |
| E-10 | ∆m ∼ H^0.5 precedent in La2−xSrxCuO4 [45] | 1 | Unsupported | Minor | High |
| E-11 | Reduced energy scales establish the incipient SDW | 2 | Partially Supported | Major | Medium |
| F-01 | Evidence for an incipient SDW revealed up to 68 T | 3 | Partially Supported | Major | Medium |
| F-02 | Comparison demonstrates SDW by substitution and pressure | 3 | Partially Supported | Major | Medium |
| F-03 | Weakening nematicity stabilises SDW | 3 | Partially Supported | Major | Medium |
| F-04 | SDW promotes the dominant pairing | 3 | Unsupported | Minor | High |
| F-05 | SDW as competing order and pairing source | 2 | Unsupported | Minor | Medium |
| F-06 | Close similarity with the pressure-induced SDW | 2 | Partially Supported | Minor | Medium |
| F-07 | Superconductivity obscures the SDW; fields above 5 T reveal it | 2 | Partially Supported | Minor | Medium |
| G-01 | SDW only detected under pressure | 1 | Supported | none | Medium |
| G-02 | Upturns used to identify SDW in FeSe | 1 | Partially Supported | Minor | Medium |
| G-03 | Field-induced AF correlations in cuprates | 1 | Supported | none | High |
| G-04 | SDW and superconductivity compete and coexist | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Bristow et al., Anomalous high-magnetic field electronic state of the nematic superconductors FeSe1−xSx, Phys. Rev. Research 2, 013309 (2020) (arXiv:1904.02522) | full_text | confirmed |
| C-002 | Z. Zajicek et al., Drastic field-induced resistivity upturns as signatures of unconventional magnetism in superconducting iron chalcogenides, Phys. Rev. B 113, 075135 (2026) (arXiv:2512.20862) | full_text | confirmed |
| C-003 | L. Xiang et al., Dome of magnetic order inside the nematic phase of sulfur-substituted FeSe under pressure, Phys. Rev. B 96, 024511 (2017) (arXiv:1704.04999) | full_text | confirmed |
| C-004 | P. Reiss et al., Quenched nematic criticality and two superconducting domes in an iron-based superconductor, Nature Physics 16, 89 (2020) (arXiv:1902.11276) | full_text | confirmed |
| C-005 | T. Terashima et al., Fermi surface reconstruction in FeSe under high pressure, Phys. Rev. B 93, 094505 (2016) (arXiv:1510.01840) | full_text | confirmed |
| C-006 | B. Lake et al., Antiferromagnetic order induced by an applied magnetic field in a high-temperature superconductor, Nature 415, 299 (2002) (arXiv:cond-mat/0201349) | full_text | confirmed |
| C-007 | A. I. Coldea et al., Evolution of the low-temperature Fermi surface of superconducting FeSe1−xSx across a nematic phase transition, npj Quantum Materials 4, 2 (2019) (read as arXiv:1611.07424v1; the arXiv listing gives this journal reference) | full_text | confirmed |
| C-008 | J. P. Sun et al., Dome-shaped magnetic order competing with high-temperature superconductivity at high pressures in FeSe, Nat. Commun. 7, 12146 (2016) | metadata | unverified |
| C-009 | K. Matsuura et al., Maximizing Tc by tuning nematicity and magnetism in FeSe1−xSx superconductors, Nat. Commun. 8, 1143 (2017) | metadata | unverified |
| C-010 | S. Kasahara et al., Electronic nematicity above the structural and superconducting transition in BaFe2(As1−xPx)2, Nature 486, 382 (2012) | metadata | unverified |
| C-011 | M. Vannette et al., Precise measurements of radio-frequency magnetic susceptibility in ferromagnetic and antiferromagnetic materials, J. Magn. Magn. Mater. 320, 354 (2008) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1–S13, Table S1) was not supplied and is not available from the arXiv listing, the source bundle or any published version. Claims A-03, B-04, E-04 and E-09 are Cannot Evaluate for this reason; A-02, E-11 and D-01 are partly affected.
- Cited papers [29], [30], [36], [40], [41], [43], [48], [49], [66] and the background references were not opened (C-008 to C-011 are recorded as unverified; statements resting on them, such as the torque benchmark [43] and the TDO convention [66], are judgement and not checked); the journal versions of C-001–C-007 were not opened (the arXiv versions were read); [38] was read as the arXiv v1 preprint, which may differ from the journal version.
- Values read off figures carry the reading uncertainties given with them (typically ± 1 K, ± 1–3 µΩcm, ± 0.01 in t).
- The record lookup in Phase 1 was rate-limited for several references; it was completed in Phase 7 (see 07_verification.md).
- The frequency, mass and activation-energy values, and the supplementary definitions of TMI, were not checked.
- An AI-assisted draft; a qualified person should check it before use.
