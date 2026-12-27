# Review of "Crystal growth, magnetic, and transport properties of the candidate altermagnet Cr1/4NbS2"

| | |
|---|---|
| Paper | arXiv:2610.17452, version v1 (12 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page read 2026-12-19; no journal version listed) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper's Supplemental Material (EDX, anisotropic displacement parameters, the χ(T) comparison with Cr1/3NbS2, the Cmag construction, the symmetrisation and further MR data) was not supplied and the claims that rest on it are marked as such. One cited source, the 1971 structural study [40], could not be opened; the review's statements about it rest on a secondary source and are marked unverified.

## 1. Summary

The paper reports the CVT growth of single crystals of Cr1/4NbS2 (CrNb4S8, P63/mmc), with Laue, XRD and SCXRD structure, EDX composition, heat capacity, magnetisation and magnetotransport, and offers the crystals as a platform for altermagnetism. The crystal growth, the structure and the presence of a transition near 140 K in ρ(T) are well supported, as are the plotted magnetisation and transport data. What is not shown is the part the title and the last abstract sentence lean on: the magnetic order is never measured, so nothing establishes that the compound is an altermagnet or even which compensated order it has (the one measured analogue, Cr1/4TaS2, is a 120° noncollinear antiferromagnet). The ferromagnetic minority phase, which dominates the low-field magnetisation and the anomalous Hall effect, is assigned to Cr1/3NbS2 intergrowths without a structural measurement, and the assignment of the magnetoresistance structure to quantum interference rests on assertion, with an inconsistent sign labelling, a field scale that does not move with temperature and magnitudes above a three-dimensional estimate. The most important single reason is the missing measurement of the magnetic structure.

**In plain language.** The authors grew small, good-looking crystals of a layered chromium–niobium sulfide that theorists have suggested might be a new kind of magnet called an altermagnet. They show the crystal structure, that the material is a metal, and that something changes near 140 K. They do not measure how the magnetic moments are arranged, which is what decides whether it is an altermagnet. Their explanation of the unusual electrical results as a quantum interference effect is a guess that other explanations can match. The crystals are useful for follow-up work, and these checks are the ones that are needed first.

## 2. What the paper establishes

- Single crystals of the hexagonal Cr1/4NbS2 phase were grown by CVT, with a refined P63/mmc structure whose cell volume and density recompute (A-01, A-03, A-04). The refinement is modest but supports the average structure.
- The resistivity is metallic with RRR ≈ 10 (Fig. 5a), with a clear kink and a second-derivative dip at ≈ 140.5 K (D-01).
- A ferromagnetic-like minority component (TC ≈ 75 K, about 0.2 μB/Cr at 2 K, ≈ 5 % by mass on the paper's assumptions) coexists with a majority phase of small, field-linear magnetisation (C-05, C-06). The paper reports this component.
- The low-temperature heat-capacity coefficients and the magnetoresistance and Hall data at the temperatures shown are reported as measured, with the exception of one text description that disagrees with Fig. 5d (B-06, D-04).
- Cr1/4NbS2 is a predicted spin-split metal in [22] (F-01, F-06), and the paper fairly reports that spin splitting is regarded as the default in antiferromagnets [38] (F-03).
- Methods done well: the structure was refined from single-crystal data and its derived numbers are internally consistent; the transport was symmetrised; the paper reports the ferromagnetic contribution and the grease-mass uncertainty in its heat capacity, and describes the origin of the transport features as open.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The magnetic order is not measured, so altermagnetism is not established (A-07, B-03, F-04)

The criteria for altermagnetism are on the magnetic structure (collinear order whose opposite-spin sublattices are connected by an operation that is neither inversion nor a translation, C-004). The paper supplies a space group (A-03) and calls it "one of the criteria", and calls the transition antiferromagnetic from small magnetisation and a susceptibility slope change (Fig. 3b, c; Fig. 4a), neither of which is sensitive to the type of order. The prediction it relies on assumes an A-type order taken from a 1971 study of powders (C-001); the nearest measured analogue, Cr1/4TaS2, is a 120° noncollinear antiferromagnet with TN = 145 K (C-002), and CoNb4Se8 was identified as an altermagnet only after neutron diffraction fixed its order (C-003). The paper does not say that the order is unmeasured, and its high-field magnetisation shows a slope that roughly doubles on cooling from 160 K to 2 K (Fig. 4a), which it does not discuss. What stands is a candidate crystal with a compatible structure. Resolve with single-crystal neutron diffraction, or χ(T) at 5–7 T along and across c.

#### I-2: The identification of TN rests on the resistivity (B-02)

The resistivity kink and a d²ρ/dT² minimum at ≈ 140.5 K are clear (Fig. 5a). The heat-capacity feature (≈ 2–3 J mol−1 K−1 on ≈ 195, peaking at ≈ 139.4 K, with ripple of ≈ ± 1 in the same window, Fig. 2 inset) does not unambiguously show a λ anomaly, and "141(1) K" is not set by it. Resolve with Cp with error bars, a fitted background and a repeat on a second crystal set.

#### I-3: The ferromagnetic minority phase is assigned to Cr1/3NbS2 intergrowths without a structural measurement (C-01)

A ferromagnetic component with TC ≈ 75 K is shown (Fig. 3a, Fig. 4a). Its identity as Cr1/3NbS2 intergrowths rests on magnitude, a lowered TC and the analogy with Cr1/4TaS2, where the minority domains were imaged (C-002); the direct χ(T) comparison is in the unsupplied Supplement, and no TEM, diffraction or neutron data are shown. A second Cr–S phase, a canted or weakly ferromagnetic matrix, or a glassy contribution are not excluded. This matters because the same assignment is used for the transport interpretation (I-4) and for sample quality. Resolve by diffraction or TEM for the √3 × √3 superlattice on the measured crystals.

#### I-4: Quantum interference is asserted for the magnetoresistance and Hall features (E-01, E-02)

The features are real: a sign change of the 9 T MR near 55 K, a minimum near 70 K, zero-field cusps, cusps at ≈ ± 3.3 T and a ≈ 25 % dip of the apparent nH (Fig. 5). No line-shape fit, coherence length or angle dependence is shown. By the sign convention of the paper's own source [74] (C-005) the negative-MR cusp at 70 K is WL-like and the positive cusp at 130 K WAL-like, the reverse of the stated order. The cusp field does not move with temperature between 35 and 110 K, which a coherence-limited crossover would not give, and an order-of-magnitude estimate (stated assumptions in E-01) puts the 50–70 K negative MR about five times above a three-dimensional weak-localisation ceiling. One of the three cited supports, [72], contains no quantum-interference result (C-006). Suppression of spin-disorder scattering, a field-driven magnetic reorientation near 3 T, and Fermi-surface-anisotropy MR are not excluded, and the Hall quantities depend on a single-band R0 from 8–9 T that can absorb the anomalous term. The paper itself says that the microscopic origins "remain an open question" and that the attribution of the disorder to the intergrowths (E-03, Minor) needs local probes. Resolve with HLN fits and ℓφ(T), MR with H ⊥ c and tilted fields, and M(H) at each temperature.

## 4. Minor and cosmetic points

- A-02: priority of single-crystal growth could not be checked; the 1971 study [40] could not be opened (Cannot Evaluate).
- A-05, A-06: "EDX analysis confirms the stoichiometry" and "high crystalline quality" are stronger than EDX precision and a few per cent of a second phase allow.
- A-08, F-05: hexagonal symmetry is not a general requirement for altermagnetism (the paper's own RuO2 is rutile); "conventional magnetic ordering" is uninformative.
- B-01, B-04, B-05, B-07: the Cp anomaly is small relative to ripple; the magnetic entropy (9.7 J mol−1 K−1) carries at least ± 1–2 J mol−1 K−1 from the Debye reference, and R ln 3 = 9.13 J mol−1 K−1 is almost as close to it as R ln 4; "released well below TN" is not shown; the comparison is to Cr1/4TaS2 ([56]) though written Cr1/3TaS2.
- C-02, C-03, C-04, C-07: the 5–6 % is an upper bound only if the intergrowth carries 3 μB/Cr; the slope change in χ−1 is gradual; μeff and θCW depend on a fitted χ0 of −2.8 × 10−3 emu mol−1, about 18 times the Pauli estimate (μeff ≈ 2.5–2.6 μB and θCW ≈ +100 K with χ0 near the Pauli value); the generalisation to "an intrinsic and unavoidable feature of these systems in general" rests on two compounds.
- D-02, D-03, D-06, D-07, D-08: RRR ≈ 10 is good but not proof of quality (and uses ρ(400 K)); the 2 K MR exponent is ≈ 1.4, not 2; the n(T) dip and the AHE sign change are not separated from the R0 systematic; the 50–75 K coincidences are partly built in.
- D-05: the text's account of the 110 K MR is the reverse of Fig. 5d (Contradicted).
- E-03: the attribution of the disorder to the Cr1/3NbS2 intergrowths is untested (Unsupported), but the paper itself calls the origins an open question and asks for local probes (p. 17–19), so it is Minor.
- E-04, F-02: [72] does not contain the result it is cited for; [39] uses DFT plus neutron diffraction, not ARPES.
- Cosmetic: wavelength 0.70173 against 0.71073 Å (Methods against Table I); Tmin/Tmax = 0.001/0.009 against ≈ 0.21 expected; Fig. 1 panel letters disagree with caption and text; "N = 13" and "per f.u." do not match Cr1/4NbS2 (CrNb4S8 is meant); Methods ranges (300 K, 7 T) differ from the figures (400 K, 5 T); sign-change temperature of the AHE given as 50 K and 70 K; "long" in the abstract against "recently" in the Introduction; [60] could not be matched to a record; the Supplemental Material link is a placeholder; no data availability statement.

## 5. Concerns raised at intake

None: this was a standard review (the run was automated and no concerns were given).

## 6. References

Seven references on the reading list were opened or attempted. [22] supports what it is cited for (a spin splitting that the source calls "modest as compared to RuO2") and shows the prediction assumes an A-type order (C-001). [56] supports the Cr1/4TaS2 comparisons but is not about Cr1/3TaS2, differs from the paper in the AHE detail, and shows a noncollinear order and imaged domains in the analogue (C-002). [39] supports altermagnetism in CoNb4Se8 from DFT plus neutrons, not ARPES (C-003). [38] supports its use (C-004). [74] supports the WL/WAL sign convention and is a thin-film system (C-005). [72] does not contain the quantum-interference result it is cited for (C-006). [40] could not be opened (C-007). Phase 7 corrected two statements about sources (C-001: the "second largest splitting" is CrSb's, not CrNb4S8's; C-006: the source is an anisotropic-Fermi-surface MR study with a tentative quantum-linear-MR argument, not a classical-MR study); neither changed a verdict. The records of all 79 references were looked up; all matched except [60], which could not be matched, and [18], [42], [46], [48], [58] and [71] which were not checked.

## 7. Methods

The structural work (Topic 1) and the plotted data are sound. Gaps (Topics 2–7): the heat-capacity reference and entropy have no uncertainty, the Curie–Weiss offset is large and drives the parameters, the Hall decomposition's R0 is not tested against the field window, no order-sensitive probe or second sample is used, and the weak-localisation reading lacks fits. Availability: no data statement and no Supplement (Topic 8). Printed inconsistencies are listed in section 4.

## 8. What would settle the open questions

The smallest set that would resolve the Major findings:

1. Single-crystal neutron diffraction, or χ(T) at 5–7 T along and across c (I-1; also decides the type of order).
2. A diffraction or TEM search for the √3 × √3 superlattice on the measured crystals (I-3).
3. HLN-type fits of the low-field MR with ℓφ(T), MR with H ⊥ c, and M(H) overlaid at each temperature (I-4).
4. Cp with error bars and a fitted background across 125–160 K, on a second crystal set (I-2).
5. The Supplemental Material, the raw data, and an uncertainty on R0 and ρAHE.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: successful growth of single crystals of Cr1/4NbS2 | established |
| A-03: SCXRD confirms P63/mmc | established |
| A-07: P63/mmc "one of the criteria for altermagnetic behavior" | established in part |
| B-02: resistivity and heat capacity "unambiguously identify" TN ∼ 141 K | established in part |
| B-03: the transition is antiferromagnetic | established in part |
| C-01: the ferromagnetic signal originates from Cr1/3NbS2 intergrowths | established in part |
| E-01: features "indicative of quantum diffusive transport phenomena" | established in part |
| F-04: "an experimental platform for probing ... altermagnetic materials" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | growth of single crystals by CVT | 1 | Supported | none | High |
| A-02 | first single crystals of Cr1/4NbS2 | 1 | Cannot Evaluate | Minor | Low |
| A-03 | SCXRD confirms P63/mmc | 1 | Supported | none | Medium |
| A-04 | Cr occupancy | 1 | Supported | none | Medium |
| A-05 | EDX composition | 1 | Partially Supported | Minor | Medium |
| A-06 | high crystalline quality | 1 | Partially Supported | Minor | Medium |
| A-07 | P63/mmc as a criterion for altermagnetism | 2 | Partially Supported | Major | Medium |
| A-08 | hexagonal symmetry "required" | 1 | Partially Supported | Minor | Medium |
| B-01 | small λ-like anomaly in Cp | 1 | Partially Supported | Minor | Medium |
| B-02 | transition temperature from ρ and Cp | 2 | Partially Supported | Major | Medium |
| B-03 | the transition is antiferromagnetic | 2 | Partially Supported | Major | Medium |
| B-04 | magnetic entropy 9.7 J mol−1 K−1 | 2 | Partially Supported | Minor | Medium |
| B-05 | most of the entropy released well below TN | 2 | Unsupported | Minor | Medium |
| B-06 | γ and β | 1 | Supported | none | Medium |
| B-07 | heat-capacity match to Cr1/3TaS2 [56] | 1 | Partially Supported | Minor | Medium |
| C-01 | the ferromagnetic signal comes from Cr1/3NbS2 intergrowths | 2 | Partially Supported | Major | Medium |
| C-02 | impurity fraction of 5–6 % | 2 | Partially Supported | Minor | Medium |
| C-03 | slope change in χ−1 near 141 K | 2 | Partially Supported | Minor | Medium |
| C-04 | μeff ≈ 3.8 μB and θCW | 1 | Partially Supported | Minor | Medium |
| C-05 | positive θCW occurs in A-type antiferromagnets | 1 | Supported | none | Medium |
| C-06 | M(H) consistent with compensated order | 1 | Supported | none | Medium |
| C-07 | intergrowths "intrinsic and unavoidable ... in general" | 2 | Partially Supported | Minor | Medium |
| D-01 | metallic ρ(T) with a sharp drop at 141 K | 1 | Supported | none | High |
| D-02 | RRR ≈ 10 "confirms the high quality" | 1 | Partially Supported | Minor | Medium |
| D-03 | low-T MR "nearly parabolic" and multi-carrier | 1 | Partially Supported | Minor | Medium |
| D-04 | negative MR at 70 K, linear and saturating | 1 | Supported | none | Medium |
| D-05 | the 110 K MR description | 1 | Contradicted | Minor | High |
| D-06 | carrier concentration dip at 50 K | 1 | Partially Supported | Minor | Medium |
| D-07 | AHE magnitude and sign change | 2 | Partially Supported | Minor | Medium |
| D-08 | common mechanism at 50–70 K | 2 | Partially Supported | Minor | Medium |
| E-01 | features "indicative of quantum diffusive transport phenomena" | 2 | Partially Supported | Major | Medium |
| E-02 | WAL at 50 K, WL at 130 K | 2 | Unsupported | Major | Medium |
| E-03 | disorder attributed to the Cr1/3NbS2 intergrowths | 2 | Unsupported | Minor | Medium |
| E-04 | citations for quantum diffusive transport | 1 | Partially Supported | Minor | Medium |
| F-01 | Cr1/4NbS2 theoretically proposed as an altermagnet | 1 | Supported | none | Medium |
| F-02 | Co1/4NbSe2 evidence "through ... DFT calculations and ARPES" | 1 | Partially Supported | Minor | High |
| F-03 | altermagnetism as the default in antiferromagnets [38] | 1 | Supported | none | Medium |
| F-04 | "an experimental platform for probing ... phenomena predicted for altermagnetic materials" | 3 | Partially Supported | Major | Medium |
| F-05 | "inversion symmetry is preserved ... conventional magnetic ordering" | 1 | Partially Supported | Minor | Medium |
| F-06 | among the few metallic altermagnet candidates [22] | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Guo et al., Spin-split collinear antiferromagnets, Mater. Today Phys. 32, 100991 (2023) [22] | full text (arXiv:2207.07592) | corrected |
| C-002 | Xie et al., Anomalous Hall effect from inter-superlattice scattering in a noncollinear antiferromagnet, Nat. Commun. 16, 5711 (2025) [56] | full text (arXiv:2411.08381, sections read) | confirmed |
| C-003 | Regmi et al., Altermagnetism in CoNb4Se8, Nat. Commun. 16, 4399 (2025) [39] | full text (arXiv:2408.08835 and the published page) | confirmed |
| C-004 | Spaldin, Cheong and Griffin, arXiv:2602.17181 (2026) [38] | abstract and opening of Sec. II | confirmed |
| C-005 | Liu et al., Phys. Rev. Lett. 108, 036805 (2012) [74] | full text of arXiv:1103.3353 (preprint of the same paper) | confirmed |
| C-006 | Mitra et al., Phys. Rev. B 99, 045119 (2019) [72] | full text (arXiv:1901.02165) | corrected |
| C-007 | Van Laar et al., J. Solid State Chem. 3, 154 (1971) [40] | metadata only | unverified |

## Appendix C: Limits of this review

- The Supplemental Material was not supplied (it is a placeholder in the paper); claims that rest on it are marked.
- [40] could not be opened. The statements about its content come from [22] and are unverified.
- [55], [59], [60], [67]–[70], [73] and [75]–[79] were not opened; no verdict depends on them for a negative finding.
- The weak-localisation magnitude in E-01 and the Pauli and core estimates in C-04 use textbook prefactors quoted from recall (no source opened) and are order-of-magnitude statements.
- Values read off plots carry reading uncertainties of about ±0.5 J mol−1 K−1 (Cp), ± 0.005–0.03 % (MR) and ± 0.005 μB (M); the reconstructions in B-04, C-04 and E-01 use the paper's tabulated parameters, not its raw data.
- No raw data are available. No independent measurement or computation of the sample was possible.
- The review was done in one pass on one model; only Phase 7 was done by a separate agent.
