# Review of "Coexistence of superconductivity and magnetic order in BaFe2S3: evidence for orbital-selective delocalization"

| | |
|---|---|
| Paper | arXiv:2610.38966, version v1 (28 Oct 2026), with appended Supplementary Information |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines high-pressure single-crystal XRD, powder neutron diffraction, Fe Kβ XES and resistivity on BaFe2S3 and concludes that superconductivity coexists with stripe antiferromagnetic order, explained by orbital-selective delocalization. The individual measurements largely hold: a Pb21m→Cmcm change between 0.3 and 1.5 GPa, stripe order with a roughly constant 1.3–1.4 µB moment up to 7.7 GPa and absent at 9.9 GPa, and a large fall of the 300 K Kβ IAD with pressure. The headline conclusion does not follow: coexistence rests on overlapping pressure intervals from separate cells whose pressure scales disagree by ~1.5 GPa (by the paper's own lattice parameters), and the "superconductivity" is two partial resistive drops with no zero resistance, field dependence or bulk probe. The most important reason is that no measurement sees both orders in the same sample at the same pressure.

**In plain language.** The authors squeezed a crystal and watched its magnetism, its atomic magnets and its electrical resistance in four separate experiments. Magnetic order survives up to about 7.7 GPa while a room-temperature measure of the iron magnets shrinks a lot. Resistance drops at about 8 GPa in a way that may be superconductivity. Because the experiments used different pressure cells that do not agree on what "7.7 GPa" means, and the superconductivity is not confirmed, the claim that magnetism and superconductivity exist together is not yet shown.

## 2. What the paper establishes

- **Structure (B-01, B-02, B-03).** Reciprocal-space maps show C-centering-violating reflections at 0.3 GPa that are gone at 1.5 GPa, and refinements show Cmcm from 1.5 to 16.5 GPa with good statistics. The paper's own Table S1 adds an unremarked 5% volume drop across this interval, which supports a transition. CIF files are deposited.
- **Magnetic order to high pressure (C-01, C-02, C-04).** The stripe-order fingerprint (½ ½ 1) is clearly present at 7.7 GPa and absent at 9.9 GPa, extending neutron data on this compound from ≤2.6 GPa [C-003, C-004] to ~10 GPa; the refined moment stays at 1.4(2)–1.3(2) µB. Raw data are deposited at ILL.
- **XES trend (D-03, D-05).** The Kβ IAD falls to ~20% of its initial value above ~12 GPa, with a standard method and a proper S = 0 reference; the authors state that IAD is also covalency-sensitive and that none of their probes is orbital-resolved.
- **Transport (E-01, E-02).** Resistivity shows the progressive suppression of the insulating state and a semiconducting low-temperature upturn persisting near 7–8 GPa.
- **Context (G-04, G-05, G-07).** Prior neutron studies were indeed limited to low pressure; theory placing the ladders near an orbital-selective Mott phase is correctly summarised (with one unfindable reference).

## 3. Main problems

### 3.1 Critical

**Coexistence of SC and magnetic order is not shown (F-01; consequent F-04).** The overlap argument (p. 5) compares a transport bracket (SC at nominal 7.5 and 8.2 GPa, Daphne 7373 DAC, ruby read at room temperature) with neutron data in a Paris–Edinburgh press (Pb gauge). The sample volumes in Tables S1 and S2 imply that the neutron "5.5" and "7.7 GPa" correspond to about 3.9 and 6.2 GPa on the XRD scale (A-04), an offset as large as the claimed overlap. Only one neutron pressure lies inside the SC bracket. SC itself is not established as bulk (E-03). No measurement of magnetic order below Tc in a superconducting sample, and no volume fractions, are given, so phase separation or filamentary SC are not excluded (F-05). Earlier reports place SC above 10–11 GPa [C-001; C-002 abstract], beyond the pressure where this paper finds the order gone, and the difference is not discussed. Resolution: neutron or µSR together with ac susceptibility in one cell at 7.5–8.5 GPa, above and below Tc, on a common pressure scale.

### 3.2 Major

- **Superconductivity is a partial resistive drop (E-03, E-04).** Fig. 4b: ≈3% downturn below ~10 K at 7.5 GPa; ≈58% drop below ~22 K at 8.2 GPa; no zero resistance, field or current dependence, shielding or repeat run. The 8.2 GPa curve is a reasonable SC candidate given the literature's 24 K [C-002]; the 7.5 GPa curve is not distinguishable from a normal-state maximum. The medium is solid at these pressures and its cited source does not cover it (A-05, C-009).
- **The "80%" headline overstates the decoupling (D-04).** Where order is still seen (≤7.7 GPa), S/S0 is 0.30–0.35 (65–70% suppression); ~80% is reached only at ≥12 GPa, where no order is detected. The local moment is measured at 300 K, the ordered moment at 10–20 K, with no justification for comparing them. S/S0 is never put on an absolute scale; if it tracks spin, µord = 1.3 µB at 7.7 GPa requires an ambient local moment of ≈4 µB (the spin-only maximum for high-spin Fe2+), i.e. nearly all remaining moment ordered, which the paper does not examine.
- **Local-moment trend not separated from covalency (D-01).** The fall is not steady (1.8 GPa above 0 GPa; 9.4 GPa above 7.1 GPa), the 0 GPa point is not at S0 = 1, errors are photon statistics only, and no line-shape analysis tests whether compression-driven covalency contributes [C-008].
- **Orbital-selective mechanism is compatible with, not singled out by, the data (F-02).** The authors themselves call it "the most natural interpretation … rather than a direct measurement". Alternatives (covalency, temperature, uniform moment reduction) are not tested.
- **Pressure scales across cells (A-04, Topic 1).** The neutron pressure uncertainty of ≤0.3 GPa is a gauge precision; across cells the offset appears to be ~1.5 GPa.
- **Phase separation excluded by argument only (F-05)** and the significance statement (G-06) depends on F-01.

## 4. Minor and cosmetic points

- C-03: "abruptly suppressed" cannot be tested with no point between 7.7 and 9.9 GPa; the detection limit at 9.9 GPa is not stated.
- C-05: ref. [9]'s metallization is at 10–11 GPa, not "initial" metallization below the loss of order.
- D-02: there is no 8 GPa XES point; 30% is the 7.1 GPa value; the nearby ordered moment is 1.3, not 1.4 µB.
- E-05: Fig. S3 shows systematic curvature against T²; A rising with pressure is not discussed.
- B-04: the ~1 GPa TN anomaly of ref. [24] [C-003] was not seen by L. Zheng et al. 2018 [C-004], which is cited only in the SI. B-05: "straightening" not quantified. B-06: exchange argument untested.
- G-01: the BaFe2S3 moment 1.3–1.5 µB is cited to ref. [16], whose record is a selenide study [C-005]; published values are 1.0–1.3 µB [C-001, C-003, C-004].
- F-06 (Contradicted): ref. [22] gives 2.8 µB for ambient BaFe2Se3; under pressure it reports 1.9–2.1 µB [C-006]. F-07 rests on it.
- G-02: Tc ≈ 24 K is from ref. [11], not ref. [9] (14–17 K) (Cosmetic). G-03: ref. [22] used XES, not RIXS.
- A-02: purity and composition are delegated to ref. [23]; no data here (Cannot Evaluate).
- Table S1 volume uncertainties are inconsistent with the lattice-parameter uncertainties (e.g. 521.58(3) Å3 at 0.3 GPa, ±1.2 Å3 propagated).
- Fig. 3b: the 0 GPa ordered moment (~1.3 µB) has no stated source.
- The main text points to XES details in the SI; there is no XES section.
- References: [18] not found at its DOI or by title; [16] title not found and its DOI points to a different paper; [22] article number given as "5–10" (is 183); [32] lacks an article number; [15] author printed "J. e. a."; [10] has a Publisher's Note (PRB 96, 159903).

## 6. References

- Supports: ref. [24] for the ~1 GPa anomaly [C-003]; SI ref. [6] for the stripe model [C-004].
- Supports in part: ref. [9] (SC under pressure; but 14–17 K at ≥11 GPa, not 24 K) [C-001]; ref. [11] (24 K, above 10 GPa; abstract only) [C-002]; ref. [22] (local-moment decrease under pressure in BaFe2Se3, but via XES, and its 2.8 µB is the ambient value) [C-006]; ref. [28] (Kβ as spin probe in molecular compounds; abstract) [C-007].
- Does not support: ref. [16] (record is a Ba1−xKxFe2Se3 study; no BaFe2S3 data) [C-005]; ref. [44] (Daphne 7373 not among the media studied; abstract) [C-009].
- Could not access: ref. [18] (no record) [C-011].
- Not read beyond record or abstract: refs. [17], [19], [20], [32] (abstracts for [19], [20], [32]); ref. [23] (sample characterisation) not opened.

## 7. Methods

- Topic 1 Pressure calibration: each gauge is standard, but four cells are put on one axis without a cross-check; lattice volumes reveal ~1.5 GPa offsets (gap).
- Topic 2 Hydrostaticity: sound for XRD (He); transport medium solid at SC pressures (gap).
- Topic 3 SC evidence: none of the discriminating tests (gap).
- Topic 4 XES: standard method and reference; S0, systematics, covalency, temperature and absolute scale not handled (gap).
- Topic 5 Neutron: clear magnetic peak and clean disappearance; single-peak refinement with honest errors; no high-T check (largely sound).
- Topic 6 Structure: good refinements and deposited CIFs (sound; minor reporting errors).
- Topic 7 Samples and data: one batch, composition not shown here; CIFs and neutron data deposited, XES and transport not (mixed).

## 8. What would settle the open questions

1. **(Resolves the Critical findings.)** In one cell at 7.5–8.5 GPa: ac susceptibility (shielding fraction) and neutron diffraction or µSR (ordered moment and magnetic volume fraction) above and below Tc, with the pressure read at low temperature.
2. **(Resolves the Critical findings, with 1.)** A common pressure scale for all data sets, e.g. from the sample's lattice parameters, and reconciliation with the 10–11 GPa SC onset of refs. [9], [11].
3. ρ(T) at 7.5 and 8.2 GPa in magnetic field and at several currents, down to the noise floor; a second transport run or sample.
4. Low-temperature Kβ XES at the neutron pressures with a covalency-aware line-shape analysis and S/S0 on an absolute scale, compared with µord.
5. Neutron points between 7.7 and 9.9 GPa and a detection limit at 9.9 GPa.
6. Corrections: refs. [16], [18], [22]; Tc attribution; Table S1 volume errors; the XES SI section.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Pb21m→Cmcm transition near 1 GPa | established |
| C-01: stripe order persists to 7.7 GPa | established |
| C-02: ordered moment nearly constant, 1.4 ± 0.2 µB | established |
| D-01: dramatic, continuous suppression of the local moment | established in part |
| D-04: decoupling; local moment suppressed by nearly 80% while order robust | established in part |
| E-03: SC with onsets ≈10 K (7.5 GPa) and ≈22 K (8.2 GPa) | established in part |
| F-01: SC and long-range AFM coexist | not established |
| F-02: dichotomy points to an orbital-selective mechanism | established in part |
| F-04: coexistence attributed to selective multiorbital response | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | All samples from one batch | 1 | Supported | none | Medium |
| A-02 | Phase purity and composition checked | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | He medium gives quasi-hydrostatic XRD | 1 | Supported | none | High |
| A-04 | Neutron pressure uncertainty < 0.3 GPa | 1 | Partially Supported | Major | Medium |
| A-05 | Daphne 7373 quasi-hydrostatic in GPa range | 1 | Unsupported | Minor | Medium |
| B-01 | C-centering violations at 0.3 GPa | 1 | Supported | none | High |
| B-02 | Pb21m→Cmcm transition near 1 GPa | 2 | Supported | none | Medium |
| B-03 | Cmcm stable to 16.5 GPa | 1 | Supported | none | Medium |
| B-04 | Transition coincides with TN anomaly | 2 | Partially Supported | Minor | High |
| B-05 | Ladder straightening, more symmetric coordination | 1 | Partially Supported | Minor | High |
| B-06 | Structural basis for enhanced superexchange | 2 | Unsupported | Minor | Medium |
| C-01 | Stripe order persists to 7.7 GPa | 2 | Supported | none | High |
| C-02 | Ordered moment constant at 1.4 ± 0.2 µB | 2 | Supported | none | Medium |
| C-03 | Abrupt suppression between 7.7 and 9.9 GPa | 2 | Partially Supported | Minor | High |
| C-04 | No broadening or gradual intensity loss | 1 | Supported | none | Medium |
| C-05 | Localized electrons shielded from metallization | 2 | Unsupported | Minor | Medium |
| D-01 | Dramatic, continuous local-moment suppression | 2 | Partially Supported | Major | Medium |
| D-02 | Half at 5 GPa, 30% at 8 GPa | 2 | Partially Supported | Minor | High |
| D-03 | Plateau at ~20% above 10 GPa | 1 | Supported | none | Medium |
| D-04 | Decoupling; ~80% suppression while order robust | 2 | Partially Supported | Major | High |
| D-05 | XES measures the local moment | 1 | Supported | none | Medium |
| E-01 | Gradual suppression of Mott state | 1 | Supported | none | High |
| E-02 | ~7 GPa: high-T metallic, low-T semiconducting | 1 | Supported | none | Medium |
| E-03 | SC onsets ≈10 K and ≈22 K | 2 | Partially Supported | Major | High |
| E-04 | SC window 6.5 ± 1 to 9.0 ± 0.8 GPa | 2 | Partially Supported | Major | Medium |
| E-05 | Fermi-liquid T² at 9.8 and 12 GPa | 1 | Partially Supported | Minor | Medium |
| F-01 | SC and AFM coexist | 3 | Unsupported | Critical | High |
| F-02 | Dichotomy points to orbital selectivity | 2 | Partially Supported | Major | Medium |
| F-03 | Remaining electrons itinerant, as in BaFe2Se3 theory | 2 | Partially Supported | Minor | Medium |
| F-04 | Coexistence attributed to multiorbital selectivity | 3 | Unsupported | Critical | High |
| F-05 | No need for phase separation or QCP | 2 | Unsupported | Major | High |
| F-06 | Selenide moment stabilizes at 2.8 µB | 1 | Contradicted | Minor | High |
| F-07 | Lower selenide Tc from fewer itinerant carriers | 2 | Unsupported | Minor | High |
| G-01 | Ambient TN ≈ 120 K, moment 1.3–1.5 µB [16] | 1 | Partially Supported | Minor | High |
| G-02 | Tc ≈ 24 K [9] | 1 | Partially Supported | Cosmetic | Medium |
| G-03 | BaFe2Se3 local moment falls without proportional loss of order [22] | 1 | Partially Supported | Minor | High |
| G-04 | Previous studies limited to low pressure | 1 | Supported | none | High |
| G-05 | Theory places BaFe2X3 near OSMP | 1 | Supported | none | Medium |
| G-06 | Model system; rare example of coexistence | 2 | Unsupported | Major | High |
| G-07 | First Fe-based SCs without square lattice | 1 | Supported | none | High |

Counts: 15 Supported, 15 Partially Supported, 8 Unsupported, 1 Contradicted, 1 Cannot Evaluate (40 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi et al., Nat. Mater. 14, 1008 (2015) [arXiv:1507.05864] | full_text | confirmed |
| C-002 | Yamauchi et al., PRL 115, 246402 (2015) | abstract | confirmed |
| C-003 | Chi et al., PRL 117, 047003 (2016) [arXiv:1606.09223] | full_text | confirmed |
| C-004 | L. Zheng et al., PRB 98, 180402 (2018) [arXiv:1807.10703] | full_text | confirmed |
| C-005 | Caron et al., PRB 85, 180405(R) (2012) [arXiv:1202.3676] | full_text | confirmed |
| C-006 | W. G. Zheng et al., Commun. Phys. 5, 183 (2022) | full_text | confirmed |
| C-007 | Vankó et al., J. Phys. Chem. B 110, 11647 (2006) | abstract | confirmed |
| C-008 | Lafuerza et al., Inorg. Chem. 59, 12518 (2020) | abstract | confirmed |
| C-009 | Klotz et al., J. Phys. D 42, 075413 (2009) | abstract | confirmed |
| C-010 | Ying et al., PRB 95, 241109 (2017) | abstract | confirmed |
| C-011 | Ref. [18] as cited (Nambu et al., PRB 92, 054520 (2015)) | none | unverified |
| C-012 | Craco & Leoni, PRB 98, 195107 (2018) | abstract | confirmed |
| C-013 | Craco & Leoni, PRB 101, 245133 (2020) | abstract | confirmed |
| C-014 | Herbrych et al., PRL 123, 027203 (2019) | abstract | confirmed |
| C-015 | Strässle et al., PRB 90, 014101 (2014) | metadata | unverified |

## Appendix C: Limits of this review

- No sub-agents were available; all phases, including Phase 7 verification, were run by one agent that wrote the review (see `07_verification.md`).
- Full texts were read for C-001, C-003, C-004, C-005 (arXiv versions) and C-006. Only abstracts were reached for refs. [11], [28], [29], [44], [10], [19], [20], [32]; APS, ACS and IOP pages were blocked. Verdicts resting on abstracts are marked Medium confidence where they matter (A-05, D-01, D-05).
- Ref. [18] could not be found; ref. [23] (sample characterisation) and ref. [40] (Pb EOS) were not opened beyond records.
- XES and transport data are not deposited; values from Fig. 3b and Fig. 4b were read from the plots (±0.01 in S/S0, ±0.02 mΩ cm).
- The SI has no XES section despite the main text's pointer.
- The XRD–neutron pressure comparison uses linear interpolation in Table S1 and assumes the powder and the crystals share one equation of state.
