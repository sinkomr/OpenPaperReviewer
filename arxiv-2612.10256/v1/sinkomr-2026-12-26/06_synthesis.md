# Review of "Electrically and Optically Induced Fractional Hybrid-Layer Generalized Wigner Crystals in Moiré Heterostructures"

| | |
|---|---|
| Paper | arXiv:2612.10256v1 (supplement included); listed as Phys. Rev. Lett. 137, 236908 (2026), published version not opened |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies a WSe2 monolayer separated by thin hBN from a MoSe2/WS2 moiré bilayer, using exciton reflectance. It reports (i) correlated states of the moiré layer, (ii) field-induced interlayer excitonic insulators at total fillings 1/4, 1/3, 2/3 and 1, and (iii) a light-enhanced, filling-selective positive trion in the monolayer, explained by hot electrons trapped at vacancy-like moiré sites. The observations in (i) and (iii) hold. The readings in (ii) and the mechanism in (iii) are only partly established: the layer densities are not measured at the hybrid states, the photo-generated electrons are not located, and the thick-spacer control is confounded. No finding is Critical.

**In plain language.** Two atom-thin layers sit close together, and the authors use light to see how electric charges arrange in them. Patterns that depend on how full the lower layer is show up clearly. There is reasonable evidence that both layers hold charge at some special fillings; that the charges pair up, or that light-made electrons hide in particular empty spots, is suggestive but indirect.

## 2. What the paper establishes

- Intralayer correlated states at 1/4, 1/3, 1/2, 2/3 and 1 seen by the 2s sensor (A-04).
- A monolayer doping onset that two different layer probes place together within about 2 mV/nm, and the turning of constant-moiré-filling lines there (B-04, B-06).
- A positive trion near zero field that appears just below the insulating fillings, in several devices (C-01, C-02).
- Under pumping it grows, keeps its filling minima, needs WSe2 excitation, and the filling positions do not move (D-01, D-04, D-05). The four-wavelength, power and temperature series are a good design.
- Equilibrium hole tunneling from MoSe2 and an interlayer-trion reading are reasonably excluded (C-03, C-04).
- The 2s features at 1/3, 2/3 and 1 continue about 6-11 mV/nm past the doping onset, where the moiré-filling lines have moved away, and Fig. S5(d) shows monolayer electrons at points on the 1/3 and 2/3 features. This is good support for hybrid states there (part of B-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Field-induced hybrid states are supported at some fillings; pairing and 1/4 are weak (B-03, B-07)

- The strongest evidence is the map: 2s features at fixed total density continue past the doping onset (6-11 mV/nm at 1/3, 2/3, 1), and raw spectra show monolayer electrons at points on the 1/3 and 2/3 features (Fig. S5(d)).
- Neither layer's filling is computed or measured; 1/4 barely passes the onset (about 4-7 mV/nm); a faint 2s band also follows the boundary between commensurate fillings; only one device is shown. The 2s sensor loses sensitivity when its own layer is doped [C-002].
- That the charges are paired across the layers rests on "suppressed trion signals" (B-03): a shallow dip is visible at 1/3, but at 2/3 the trion shows no local minimum.

![Fig. 3(b): no local trion minimum at the lower dashed line](figures/fig3b.png)

*What to look at: the two negative-trion lines through the lower dashed line (nu_t = 2/3, Vb = -0.58 V) show no local minimum. From Fig. 3(b) of Guo et al., arXiv:2612.10256v1; CC BY 4.0; cropped, with the voltage axis of panel (a) placed beside it.*

- At total filling 1, the missing trion alone does not show electrons in WSe2 (B-02, Minor); earlier work used a positive trion signal plus a moiré-layer filling probe [C-001].
- Precedent: the paper's reference [41] already reports weaker hybrid states at 2/3 and 1/3 (hole side, a WSe2/WS2 moiré) [C-001, read as a preprint]. This supports plausibility; the paper does not cite it for this.

**Resolution.** Monolayer and moiré densities at each circled point, and 2s weight against field at fixed total filling, in two devices.

#### I-2: The light-induced holes are shown; their mechanism is not (D-07, D-08)

- The paper's data show holes in WSe2 that depend on moiré filling. They do not show where the electrons are (D-07).
- A simpler reading is not tested: photo-excited electrons moving from WSe2 into the MoSe2 conduction band, with the moiré state modulating the rate or retention. The paper dismisses optical injection in one sentence, citing [44]. That work reports optical charge separation across hBN without any moiré (electrons in MoSe2, holes in WSe2) [C-004, read as a preprint], but at microwatt power and MoSe2/WSe2 spacers of at most five layers, thinner than here; so it neither establishes nor excludes it in this device.
- Trap or contact charging whose rate follows moiré screening is argued against from the wavelength dependence, but not tested (D-08).

**Resolution.** A pumped moiré-free region over the same spacer; decay time against filling; a moiré-layer signature of the added electrons. A decay or spacer dependence identical without moiré would falsify the trapping picture.

#### I-3: The 6 nm control does not test the spacer argument (E-04)

- In Device 3 the monolayer is electron-doped (strong negative trions from about +1 V, Fig. S14(b)) across the gate range where the moiré layer fills. A positive trion would not be expected there at any spacer thickness.
- It is also one device with no 2s data and no pumped spectra, and no required level of modulation is determined.

**Resolution.** A 6 nm device with the monolayer held neutral across the fractional fillings, with 2s data and pumping.

## 4. Minor and cosmetic points

- A-02: MoSe2/WS2 type-I alignment is field-tunable; [48] puts a transition near 0.15 V/nm, close to the fields used [C-007].
- A-03: moiré density estimates differ by 32% (2.7 vs 3.56e12 cm^-2) but are called comparable; the axes use the geometric one.
- A-06: the monolayer is neutral at -85.3 mV/nm only up to about nu_m = 1, as the text partly says.
- B-05: Fig. S5(c) draws the same boundary as S5(a), so the lower-threshold test is not shown.
- B-02: see I-1.
- B-08: no density supports the stated breakdown criterion.
- C-05: the cited work does not by itself make optical injection unlikely.
- D-02, D-03: effective densities are order-of-magnitude, about a 5% change on the calibration offset at the low end; probe-only values near 1/3 (about 1.1e11) exceed all 13.6 nW values.
- D-06: that the WSe2 populations are "hot" is untested; WSe2 excitation itself is shown.
- E-02: the field trend does not single out binding to vacancy-like sites over other charge separation.
- E-06: smoothing factors use an 8 nm period; the measured density implies 6.5 nm and 0.20, 0.11, 0.021.
- E-07: visibility at 22 K does not by itself show a higher energy scale; Fig. S13 has no filling marks.
- F-03: the outlook has no supporting data.
- "~ 3 nm" (Note 1) and "~ 3.4 nm" are both given for the spacer.

## 6. References

[41], [54], [57], [58], [6], [38], [43] support their uses; [41] also reports fractional hybrid states, not attributed to it. [48] supports in part (low field). [44] supports in part: long lifetimes yes; its spacers and powers do not settle injection here. All but [48] were read as preprints. Reference [20] has a published correction (record only) and is background.

## 7. Methods

Sound: dual-layer sensing for the onset, the wavelength and power series, checks for filling shifts. Gaps: no layer densities at hybrid states; inconsistent density calibration without uncertainties; no gate line cuts through the field-induced features; unstated derivative parameters; no dynamics or moiré-free control; one device for the field result; a confounded thick-spacer control; no data deposit.

## 8. What would settle the open questions

1. Monolayer and moiré-layer densities through each circled point (I-1).
2. Pumped moiré-free region and trion decay time against filling (I-2).
3. A 6 nm device with a neutral monolayer, 2s data and pumping (I-3).
4. Raw spectra, both threshold boundaries, uncertainties, and a second device for Fig. 3.

No finding is Critical; items 1-3 resolve the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: intralayer integer and fractional states | established |
| B-07: hybrid excitonic insulators at 1/4, 1/3, 2/3, 1 | established in part |
| C-02: trion just before insulating fillings | established |
| D-01: pump-enhanced, filling-selective trion | established |
| D-07: hot electrons trapped at moiré vacancies | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | spacer suppresses tunneling | 1 | Supported | none | Medium |
| A-02 | type-I alignment of MoSe2/WS2 | 1 | Partially Supported | Minor | Medium |
| A-03 | two moiré-density estimates | 1 | Partially Supported | Minor | High |
| A-04 | intralayer correlated states | 1 | Supported | none | High |
| A-05 | assigning nu_m = 1 | 1 | Supported | none | Medium |
| A-06 | WSe2 neutral at -85.3 mV/nm | 1 | Partially Supported | Minor | High |
| B-01 | trion weak and 2s strong at 0.70 V | 1 | Supported | none | High |
| B-02 | hybrid state at nu_t = 1 from trion suppression | 2 | Partially Supported | Minor | Medium |
| B-03 | trion suppression at the fractional states | 2 | Partially Supported | Major | Medium |
| B-04 | the doping boundary | 1 | Supported | none | Medium |
| B-05 | lower threshold extends the region | 1 | Unsupported | Minor | High |
| B-06 | lines tilt in region II | 1 | Supported | none | High |
| B-07 | interlayer excitonic insulators at 1/4, 1/3, 2/3, 1 | 2 | Partially Supported | Major | Medium |
| B-08 | breakdown when WSe2 density exceeds vacancies | 2 | Unsupported | Minor | High |
| B-09 | consistency with earlier Mott excitonic insulators | 1 | Supported | none | High |
| C-01 | discrete features are intralayer positive trions | 1 | Supported | none | Medium |
| C-02 | trion appears just before the insulating fillings | 2 | Supported | none | High |
| C-03 | hole tunneling suppressed by the valence offset | 1 | Supported | none | Medium |
| C-04 | energy identical to A+ in two devices | 1 | Supported | none | Medium |
| C-05 | direct optical injection of interlayer excitons unlikely | 2 | Partially Supported | Minor | Medium |
| D-01 | pumping enhances the trion, fillings stay suppressed | 2 | Supported | none | High |
| D-02 | effective hole density 1e10 to 1e11 | 2 | Partially Supported | Minor | Medium |
| D-03 | density increases substantially with power | 1 | Partially Supported | Minor | High |
| D-04 | enhancement needs WSe2 excitation | 1 | Supported | none | High |
| D-05 | filling positions unshifted | 1 | Supported | none | Medium |
| D-06 | hot populations in WSe2 | 2 | Partially Supported | Minor | Medium |
| D-07 | electrons trapped at vacancy-like sites | 2 | Partially Supported | Major | Medium |
| D-08 | nonequilibrium hybrid response, not defects or hBN | 2 | Partially Supported | Major | Medium |
| E-01 | field dependence of the trion | 1 | Supported | none | High |
| E-02 | field controls interlayer binding | 2 | Partially Supported | Minor | Medium |
| E-03 | suppressed response in Device 3 | 1 | Supported | none | Medium |
| E-04 | 6 nm spacer smooths the potential below threshold | 2 | Unsupported | Major | High |
| E-05 | 2.5 nm device behaves similarly | 1 | Supported | none | Medium |
| E-06 | smoothing factors | 1 | Partially Supported | Minor | High |
| E-07 | feature up to 22 K | 2 | Partially Supported | Minor | Medium |
| F-01 | light can induce these phases | 1 | Supported | none | Medium |
| F-02 | interlayer distance estimate | 1 | Supported | none | High |
| F-03 | route to nonequilibrium hybrid crystals | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Zhang et al. (doi:10.1038/s41567-022-01702-z) | full_text | corrected |
| C-002 | J. Gu et al. (doi:10.1038/s41567-022-01532-z) | full_text | confirmed |
| C-003 | Y. Xu et al. (doi:10.1038/s41586-020-2868-6) | full_text | confirmed |
| C-004 | A. Tüğen et al. (doi:10.1103/stgs-2s58) | full_text | corrected |
| C-005 | P. Rivera et al. (doi:10.1038/ncomms7242) | full_text | confirmed |
| C-006 | E. Torun et al. (doi:10.1103/PhysRevB.97.245427) | full_text | confirmed |
| C-007 | J. Kistner-Morris et al. (doi:10.1038/s41467-024-48321-1) | full_text | confirmed |
| C-008 | L. Ma et al. (doi:10.1038/s41586-021-03947-9) | full_text | confirmed |
| C-009 | F. Mahdikhany et al. (doi:10.1103/wktk-zl2r) | full_text | confirmed |
| C-010 | B. Gao et al. (doi:10.1038/s41467-024-46616-x) | abstract | confirmed |
| C-011 | R. Xiong et al. (doi:10.1126/science.add5574) | abstract | confirmed |
| C-012 | J. von Milczewski et al. (doi:10.1103/PhysRevLett.133.226903) | abstract | confirmed |
| C-013 | D. Fausti et al. (doi:10.1126/science.1197294) | abstract | confirmed |
| C-014 | C. Zerba et al. (doi:10.1103/PhysRevLett.133.056902) | abstract | confirmed |
| C-015 | A. Julku et al. (doi:10.1103/PhysRevB.106.134510) | abstract | confirmed |
| C-016 | H. Yang and Y.-H. Zhang (doi:10.1103/PhysRevB.110.L041115) | abstract | confirmed |
| C-017 | C. Jin et al., Author Correction (doi:10.1038/s41586-019-1206-3) | metadata | unverified |

## Appendix C: Limits of this review

- The published PRL version and its supplement were not opened (publisher returned 403); the review is of arXiv v1.
- Most sources were read as preprints. F-01 rests on abstracts for several references; [24]-[34] were not all read, and [7]-[21], [35]-[37], [49]-[51], [55], [56] were not opened beyond records. The correction notice to [20] (C-017) was confirmed only from its record, so citation verification is partial.
- Values from colour maps are approximate; the trion contrasts in B-03 are read from rendered images, not data.
- No raw data are available. Derived numbers assume geometric capacitance and, where noted, 5% absorption.
