# Review of "Magnetic order in epitaxial (La2/3Sr1/3MnO3)3/(BaTiO3)3 trilayer heterostructures"

| | |
|---|---|
| Paper | arXiv:2610.23556v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetometry and neutron diffraction on (LSMO)3/(BTO)3 superlattices. The data support hysteretic, ferromagnetic-like response in the plane at room temperature in one sample, and the absence of sharp half-integer reflections of the size drawn for four antiferromagnetic models. The broader statements go further than this. The mechanism (weak coupling through BaTiO3 giving high-temperature ferromagnetism) is not tested; no data above 300 K are shown; out-of-plane remanence is shown only at 10 K; only one antiferromagnetic propagation vector was examined; two nominally identical samples differ by about a factor of two in moment per Mn; and the table of predicted neutron intensities does not match the drawn models.

**In plain language.** The films are magnetic, and a particular kind of hidden alternating magnetism was looked for and not seen. The paper does not measure how hot the films can get before losing magnetism, or show why they are magnetic. Some numbers in it do not agree with each other.

## 2. What the paper establishes

- A coherent, ordered film/substrate interface in the imaged region of one sample (narrower form of B-03).
- Magnetic hysteresis in both measured samples (E2 from 5 to 300 K in plane; E1 at 10 K, along a and c) (E-03, narrower forms of E-04, E-05).
- No peaks at the measured half-integer positions, with a clean choice of reflections free of nuclear intensity (narrower forms of D-02, D-03). That models with a uniform period cannot be tested this way is correctly stated (C-06).
- The reduced moment's cause is left open, as the data require (F-03).
- The earlier report of a transition near 650 K in a similar superlattice is cited faithfully in Sec. I (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Interlayer-coupling mechanism is not tested (F-01)

No measurement varies the coupling through BaTiO3. The empty antiparallel-stacking scans and the hysteresis fit ferromagnetic alignment across it, but do not show that weak coupling produces the ferromagnetism or a high transition temperature. Data for the other stackings named in Sec. II are not shown. The cited earlier work attributes the high transition temperature to orbital order in the central LSMO layer, with coupling through a weakly metallic BaTiO3 obtained by calculation [C-001]. A BaTiO3-thickness series would test the statement.

### 3.2 Major

#### I-2: 600 K is not measured on these samples (F-02)

The data stop at 300 K, and Sec. I says the measurements at the transition were inconclusive. The value rests on a different 25-period sample [C-001]. Magnetisation above 300 K on E1 or E2 would resolve it.

#### I-3: Room-temperature remanence and field-direction claims (E-04, E-05)

Fig. 6 gives about 0.40 µB/Mn at 300 K; 0.5 is the 100 K value. The a versus c comparison (Fig. 7) is at 10 K only.

#### I-4: The two magnetometry samples disagree (E-01)

At 10 K and 5 T, E2 is about 3.15 µB/Mn and E1 about 1.65; remanence 0.6 against 0.25. A smaller sample area cannot change a per-Mn value if normalised correctly.

#### I-5: Neutron predictions and what the nulls exclude (C-05, D-02, D-04)

For the trilayers of Fig. 3, the uniform pattern (model 6) is strong at (1 0 1/2) and the + − + pattern (model 8) at (1 0 5/2); Table I has them the other way round (C-05, Minor on its own: both positions were measured, so correcting the labels does not restore either model). Fig. 4 curve heights (about 150-210 counts) do not follow Table I in their ratios, nor the stated normalisation (406-653 counts). The assumed moment is not given; a moment near 1 µB would give only a few tens of counts (estimate with stated assumptions). The (0 0 5/2) points scatter by about ±2 counts where about ±6 is expected. Only order with period doubled along c and ferromagnetic planes was tested, so "most" non-zero-Q structures is not shown.

#### I-6: The two-fold axis does not follow from the loops (C-04)

Remanence along whichever direction was magnetised occurs with or without a symmetry axis, and the SQUID records only the component along the field.

#### I-7: Structural order is asserted more strongly than shown (B-03)

One interface image showing about 12 nm of film from a 58 nm stack; XRD not shown; magnetisation does not test defects.

#### I-8: Neutron diffraction has not yet elucidated a magnetic structure (F-04)

The data show feasibility of testing some antiferromagnetic models; the ferromagnetic part is inaccessible as measured.

## 4. Minor and cosmetic points

- Table II uses the STEM distances, not the XRD set the text names; O atom pairs have duplicate coordinates (B-05).
- The R-3c cell description does not fit its own parameters (B-06).
- Strain-only enhancement of Tc conflicts with results on plain LSMO/STO films [C-003] (A-02).
- The irrep rule omits the two-dimensional representation; in-plane magnetisation does not exclude a P4mm crystal structure (C-02, C-03). Tilts and a c mirror are not examined (C-01).
- No data for the XRD period, the D10+ gain or the degradation (B-02, D-01, A-04).
- (0 0 6) and parts of the 00l line are not shown (D-03); the diffuse-scattering argument has no estimate (D-05).
- Table I assigns models 6 and 8 the wrong way round and Fig. 4 heights do not follow it (C-05; see I-5).
- E1's lower moment explanation (E-02), domain argument (E-07), ground-state wording (E-08), remanence direction (E-06), in-plane parameter without diffraction (B-04).
- References [2] and [3] carry wrong author lists; "[Bibes2011]", "[Chatterji2008]", "[RodriguezCarvajal1993]" are unresolved keys; reference [7] was not found at the printed volume and page; reference [3] may not be the intended source for half-metallicity.
- The abstract has a broken sentence ("no antiferromagnetic at non-zero wavevector Bragg peaks").

## 6. References

Ref. [2] supports the Sec. I statements but not the F-01 mechanism, and its authors are listed wrongly. Ref. [6] supports the in-plane easy axis of the reference film, which orders at 260 K with 3.5 µB (quoted as about 3). Ref. [3] could not be judged from its abstract, and its authors are listed wrongly. Ref. [7] was not found.

## 7. Methods

Sound: nominally identical samples assigned to different probes; several temperatures; explicit substrate measurement; reflections chosen free of nuclear intensity. Gaps: no raw data or normalisation for SQUID; no moment, counting times or limits for neutrons; symmetry analysis omits a representation; no availability statement.

## 8. What would settle the open questions

1. M(T) above 300 K and 300 K loops along [100] and [001], with raw and substrate data, on both samples.
2. Corrected Table I and Fig. 4 with moment, counting times and limits; raw neutron counts.
3. A BaTiO3-thickness series (the other stackings already grown).
4. Neutron scans at in-plane propagation vectors.
5. Full-thickness STEM with element maps and the XRD scans.

Items 1 and 3 are the smallest set that addresses the Critical finding and the 600 K claim.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: exceptional order, no defects | established in part |
| D-02: four AFM models eliminated | established in part |
| D-04: most non-zero-Q AFM ruled out | established in part |
| E-04: 0.5 µB/Mn remanence at room temperature | established in part |
| E-05: in-plane or out-of-plane by field | established in part |
| F-01: weak coupling through BTO gives ferromagnetism | not established |
| F-02: persists to about 600 K | established in part |
| F-04: neutron diffraction powerful tool | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Critical temperature taken from ref. [2] | 2 | Supported | none | High |
| A-02 | In-plane expansion said to raise Tc above bulk | 2 | Partially Supported | Minor | High |
| A-03 | Half-metallicity | 1 | Supported | none | Medium |
| A-04 | Critical-temperature measurements said to be inconclusive | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Samples | 1 | Supported | none | High |
| B-02 | Superlattice period | 1 | Cannot Evaluate | Minor | High |
| B-03 | Crystalline order and absence of defects | 2 | Partially Supported | Major | High |
| B-04 | In-plane lattice parameter | 1 | Partially Supported | Minor | Medium |
| B-05 | Which interlayer distances entered the calculation | 1 | Contradicted | Minor | High |
| B-06 | Description of the bulk LSMO cell | 1 | Contradicted | Minor | High |
| C-01 | P4mm as starting symmetry | 1 | Partially Supported | Minor | Medium |
| C-02 | Irrep rule on a four-fold axis | 1 | Partially Supported | Minor | High |
| C-03 | In-plane component excludes P4mm | 2 | Partially Supported | Minor | High |
| C-04 | Existence of a two-fold axis | 2 | Unsupported | Major | High |
| C-05 | Calculated intensities (Table I) | 2 | Contradicted | Minor | High |
| C-06 | Models 3 and 7 are not testable | 1 | Supported | none | High |
| D-01 | D10+ gain | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | The four AFM models are eliminated | 2 | Partially Supported | Major | Medium |
| D-03 | No other peaks on 00l | 1 | Partially Supported | Minor | High |
| D-04 | Most non-zero-Q antiferromagnetism ruled out | 2 | Partially Supported | Major | High |
| D-05 | Diffuse intensity too weak to detect | 2 | Unsupported | Minor | Medium |
| E-01 | E1 and E2 give similar results | 1 | Partially Supported | Major | High |
| E-02 | Smaller surface explains E1 | 1 | Unsupported | Minor | High |
| E-03 | Remanence is a lower bound | 1 | Supported | none | Medium |
| E-04 | Room-temperature remanence of 0.5 µB/Mn | 2 | Partially Supported | Major | Medium |
| E-05 | Field-selected in-plane or out-of-plane remanence at room temperature | 2 | Partially Supported | Major | High |
| E-06 | Remanence lies along the applied direction | 2 | Partially Supported | Minor | High |
| E-07 | Loop shape does not suggest domains | 2 | Unsupported | Minor | Medium |
| E-08 | Field prepares a specific ground state | 2 | Unsupported | Minor | High |
| F-01 | Weak coupling through BTO gives ferromagnetism | 3 | Unsupported | Critical | High |
| F-02 | Ferromagnetism persists to about 600 K | 3 | Partially Supported | Major | High |
| F-03 | Cause of the reduced moment is undetermined | 1 | Supported | none | High |
| F-04 | Neutron diffraction as a powerful tool | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sadoc et al., doi:10.1103/PhysRevLett.104.046804 | full_text | confirmed |
| C-002 | Himanshu et al., doi:10.1016/j.tsf.2024.140411 | full_text | confirmed |
| C-003 | Huijben et al., doi:10.1103/PhysRevB.78.094413 | full_text | corrected |
| C-004 | Park et al., doi:10.1038/33883 | abstract | confirmed |
| C-005 | Hibble et al., doi:10.1088/0953-8984/11/47/308 | abstract | confirmed |
| C-007 | Sawicki et al., doi:10.1088/0268-1242/26/6/064006 | abstract | confirmed |
| C-008 | Garcia et al., doi:10.1063/1.3060808 | full_text | confirmed |
| C-009 | Tokura et al., doi:10.1143/JPSJ.63.3931 | abstract | confirmed |
| C-010 | Ramirez et al., doi:10.1088/0953-8984/9/39/005 | abstract | confirmed |
| C-011 | Chatterji et al., doi:10.1103/PhysRevB.77.212403 | abstract | confirmed |
| C-012 | Rodriguez-Carvajal et al., doi:10.1016/0921-4526(93)90108-I | metadata | unverified |

## Appendix C: Limits of this review

- Ref. [5] (thesis) and the published versions of refs. [2] and [6] were not opened; some hosts were blocked by the network policy.
- Refs. [4], [8] and [1] were checked at abstract level; Sawicki et al. at abstract level; Park et al. at abstract level; [9] at record level only.
- No raw data exist for the review; values read from figures carry the stated reading errors.
- The structure-factor estimates assume λ = 2.36 Å, <j0> Mn3+ form factor and a simple Lorentz factor, with no absorption or footprint correction. The model 6/8 comparison does not depend on these.
