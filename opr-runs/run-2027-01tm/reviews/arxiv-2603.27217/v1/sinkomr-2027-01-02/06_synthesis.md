# Review of "Distinguishing impurity-induced bound states from Majorana-like zero-energy peaks in strained CsCa2Fe4As4F2 by scanning tunneling microscopy"

| | |
|---|---|
| Paper | arXiv:2603.27217v1 |
| Notices on the paper | none found (arXiv abstract page, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM/STS on CsCa2Fe4As4F2: a full multigap superconducting state, several defect types with in-gap states, and a zero-bias peak on one defect type that it attributes to nearly degenerate Yu-Shiba-Rusinov (YSR) states rather than a Majorana mode. The gap, the defect classes and the presence of the peak on all 11 defects shown are well supported. The attribution is supported only in part. The most important reason is that the deconvolved spectrum used to place the peak off zero with side peaks (Fig. 4(e)) does not match the raw spectrum it is derived from (Fig. 4(d)): removing the tip gap should move the outer peaks from about ±4.9 to about ±3.5 meV, and they stay at ±4.9 meV. The raw intensity asymmetry in Fig. 4(d) and the tip-approach data still argue against an isolated Majorana mode at the few defects studied. The strain claims lack a strain measurement and an unstrained control.

**In plain language.** The authors looked with a very sensitive microscope at a superconductor and found a sharp signal at zero energy near certain flaws. Such a signal could be an exotic "Majorana" state or something ordinary. The paper's case for "ordinary" is reasonable but weaker than stated, and one processed graph it relies on does not agree with the raw measurement. Its statements about the effect of stretching the crystal are not yet tested.

## 2. What the paper establishes

- A hard superconducting gap with more than one gap scale (B-01).
- Three spectroscopically distinct point-defect types with in-gap states (C-01); a Cs-site vacancy that is nearly invisible to a metal tip (C-03) and a line of vacancies that raises low-energy conductance (C-04).
- A near-zero-bias peak on all eleven labelled type-IV defects (D-01).
- A √2 × √2 surface lattice (A-01) and a correctly cited history of conflicting nodal and nodeless reports (A-04).
- Methods done well: measurement at 80 mK, a superconducting tip calibrated on Pb(111) that recovers both Pb gaps, field data taken away from vortices, and tip-approach series that test the peak directly.

## 3. Main problems

No finding is Critical: the headline conclusion that the peak need not be a Majorana mode survives in narrower form.

### 3.2 Major

#### I-1: The deconvolved spectrum is inconsistent with the raw spectrum (D-03)

Read from Fig. 4 (±0.15 meV for broad peaks): the outer peaks are at about -4.9/+4.9 meV in the raw Pb-tip spectrum (labelled ±(Δtip+Δ1)) and -4.9/+4.8 meV after deconvolution. With Δtip = 1.372 meV (Fig. 8(a)) they should be near ±3.5 meV; elsewhere they do move inward (Fig. 3(a) to 3(c); Fig. 8). Fig. 4(e) agrees with the metallic-tip peaks near ±5.2 meV, so the fault may lie in the axis or labels of Fig. 4(d). The sharp raw peaks labelled ∓Δtip, at ∓1.19 meV, also sit 0.18 meV inside the calibrated tip gap. Two readings remain [C-004]: a tip gap of 1.19 meV (states at zero and 0.35 meV), or 1.37 meV (a state at ±0.18 meV, with the thermal copy oddly the taller). What survives without deconvolution is a strong intensity asymmetry and a second sharp pair: the structure is not one symmetric zero-energy resonance. The off-zero energy and the deconvolved side peaks are not established. Resolution: state the tip gap for this spectrum, and show that the deconvolved curve convolved with the tip DOS reproduces Fig. 4(d).

#### I-2: The YSR, near-degeneracy and "rather than Majorana" conclusions outrun the evidence (D-05, D-06, E-01, E-02, E-03, C-02)

No measurement shows that defect IV is magnetic; [36], cited for this, shows moments at As vacancies in another compound [C-023], and [37] could not be opened. No splitting or shift is resolved up to 5 T. A g = 2 YSR pair would separate by about 0.58 meV, which the 5 T widths exclude for two of four defects and could hide in the other two [C-009]; the paper does not discuss this. Of the two tip-approach series, Fig. 5(b) splits by about ±0.14 meV only at the highest conductances, while Fig. 5(a) drifts to negative energy and fades without a symmetric pair. Conductance is in arbitrary units, so the 2e²/h criterion is not tested. The established statement is narrower: at the defects studied the peak does not behave like an isolated Majorana mode, and an impurity origin is plausible. Resolution: absolute-unit conductance against transmission on many defects, and a field or spin-polarised test of magnetism.

#### I-3: Strain effects are inferred without a strain measurement or control (B-02, B-03, B-05)

The gap claim rests on two point spectra either side of a wrinkle. Δ1 and Δ3 differ beyond reading error; Δ2 (5.75 against 5.5 ± 0.3 meV) does not. The proposed route to seeing more gaps, orbital tilt, gives, from the height profile, an admixed weight of order 1e-5 on the broad undulations and about 2e-4 at the narrow trench (an estimate assuming the orbitals tilt with the surface). The anisotropic scattering is seen, but no unstrained region is shown. Resolution: strain maps and gap maps across several wrinkles and a flat area.

#### I-4: The pairing-symmetry inference rests on one weak vacancy spectrum (C-06, C-07)

The sign-change argument needs an isolated non-magnetic scatterer that breaks pairs [C-010]. The Cs-vacancy assignment is "probably"; the evidence is one superconducting-tip spectrum (Fig. 3) and raised low-energy conductance on one line defect (Fig. 2(c)), and subsurface defects are dense. The data are compatible with s± and do not discriminate it. Resolution: statistics on isolated vacancies, or a phase-sensitive interference analysis.

## 4. Minor and cosmetic points

- A-06: the Cs-terminated surface is cited to [27], which studies KCa2Fe4As4F2; [26] would support it.
- A-07: [28] describes solid-state polycrystalline KCa2Fe4As4F2, not self-flux CsCa2Fe4As4F2 crystals; give the actual recipe and Tc.
- A-05: the strain-free STM comparison is to the K compound.
- A-02: wrinkles show height modulation; strain and its cause are not measured.
- A-03: the statement that no topological report exists was not checked exhaustively.
- A-08: the cited works report peaks interpreted as Majorana modes, which is weaker than direct observation.
- B-04: ARPES agreement holds for nodelessness; gap sizes differ and [25] is on the K compound.
- B-06: the tip DOS plotted in Fig. 8(b) peaks near 1.48 meV, not 1.39 meV as its stated parameters give without thermal smearing; Teff = 1.00 K against 80 mK should be discussed.
- C-05: state how many Cs vacancies were measured.
- D-02: 0.22 meV is narrower than all 0 T widths in Fig. 4(g) (about 0.29 to 0.48 meV) and is near the instrumental limit.
- D-04: "only slightly suppressed at 2 T" understates a fall of about 20 to 65% in Fig. 4(h).
- D-07: the cited impurity-state behaviour fits Fig. 5(b) better than Fig. 5(a).
- Wording: the text places type-II states at -2 meV while the line-cut arrows are near -1.3 and +1.1 meV.

## 6. References

Supporting their use: [7], [26], [42], [50], [51]. Supporting in part: [1], [25], [27], [36], [40], [48]. Not supporting: [28] (growth). Not readable in full: [30] (record only), [31] (abstract), [37] (record only).

## 7. Methods

Sound: millikelvin spectroscopy, tip calibration on Pb, vortex-free field measurements. Gaps: deconvolution not reproducible from the description and inconsistent in Fig. 4; modulation convention and effective temperature unclear; no strain measurement or control; two defects for tip approach; growth recipe mis-referenced; data on request only.

## 8. What would settle the open questions

1. Forward-model check of Fig. 4(e) against Fig. 4(d), with kernel and tip gap (smallest step, no new measurement).
2. Conductance in units of 2e²/h against transmission on many type-IV defects.
3. A magnetic test of defect IV (finer field series or spin-polarised STM).
4. Strain maps and an unstrained control.
5. Statistics on isolated Cs vacancies.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: full multiband gap | established |
| B-03: strain modulates gap sizes | established in part |
| C-06: all defects break pairs | established in part |
| C-07: sign-changing pairing | established in part |
| D-01: zero-bias peak on defect IV | established |
| E-01: behaviour incompatible with Majorana modes | established in part |
| E-02: nearly degenerate YSR origin | established in part |
| E-03: systematic identification methods established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cs surface reconstruction | 1 | Supported | none | Medium |
| A-02 | wrinkles imply unidirectional strain | 2 | Partially Supported | Minor | Medium |
| A-03 | no prior topological report | 1 | Cannot Evaluate | Minor | Low |
| A-04 | earlier nodal-gap reports | 1 | Supported | none | Medium |
| A-05 | strain-free STM shows fewer gaps | 2 | Partially Supported | Minor | Medium |
| A-06 | Cs surface attributed to [27] | 1 | Unsupported | Minor | High |
| A-07 | growth attributed to [28] | 1 | Unsupported | Minor | High |
| A-08 | MZMs directly observed elsewhere | 2 | Partially Supported | Minor | Medium |
| B-01 | full multiband gap | 1 | Supported | none | High |
| B-02 | strain reveals more gaps | 2 | Unsupported | Major | Medium |
| B-03 | strain modulates gap sizes | 2 | Partially Supported | Major | Medium |
| B-04 | agreement with ARPES | 1 | Partially Supported | Minor | Medium |
| B-05 | strain-induced nematicity | 2 | Partially Supported | Major | Medium |
| B-06 | deconvolution validated on Pb | 2 | Partially Supported | Minor | Medium |
| C-01 | three defect types with in-gap states | 1 | Supported | none | High |
| C-02 | defects II-IV magnetic | 2 | Unsupported | Major | Medium |
| C-03 | Cs vacancy, metal tip: no change | 1 | Supported | none | High |
| C-04 | Cs line defect raises low-energy DOS | 1 | Supported | none | Medium |
| C-05 | Cs vacancy states with Pb tip | 2 | Partially Supported | Minor | Medium |
| C-06 | all defects break pairs | 2 | Partially Supported | Major | Medium |
| C-07 | sign-changing pairing | 2 | Partially Supported | Major | Medium |
| D-01 | zero-bias peak on all type IV | 2 | Supported | none | High |
| D-02 | 0.22 meV width | 2 | Partially Supported | Minor | Medium |
| D-03 | deconvolved off-zero peak and side peaks | 3 | Partially Supported | Major | Medium |
| D-04 | field suppression | 2 | Partially Supported | Minor | High |
| D-05 | field response excludes MZM | 3 | Partially Supported | Major | Medium |
| D-06 | splitting with transmission | 2 | Partially Supported | Major | High |
| D-07 | resembles impurity states | 2 | Partially Supported | Minor | Medium |
| E-01 | incompatible with MZM | 3 | Partially Supported | Major | Medium |
| E-02 | nearly degenerate YSR states | 2 | Partially Supported | Major | Medium |
| E-03 | systematic methods established | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. X. Yin et al., Nat. Phys. 11, 543 (2015) | full_text | confirmed |
| C-002 | W. Duan et al., Phys. Rev. B 103, 214518 (2021) | full_text | confirmed |
| C-003 | Z. C. Wang et al., J. Am. Chem. Soc. 138, 7856 (2016) | full_text | confirmed |
| C-004 | M. Ruby et al., Phys. Rev. Lett. 115, 197204 (2015) | full_text | corrected |
| C-005 | D. Chatzopoulos et al., Nat. Commun. 12, 298 (2021) | full_text | confirmed |
| C-006 | H. Huang et al., Commun. Phys. 3, 199 (2020) | full_text | confirmed |
| C-007 | S. Karan et al., Nat. Commun. 15, 459 (2024) | full_text | confirmed |
| C-008 | P. Fan et al., Nat. Commun. 12, 1348 (2021) | full_text | confirmed |
| C-009 | T. Machida, Y. Nagai and T. Hanaguri, Zeeman effects on Yu-Shiba-Rusinov states, Phys. Rev. Research 4, 033182 (2022) | full_text | confirmed |
| C-010 | P. J. Hirschfeld et al., Rep. Prog. Phys. 74, 124508 (2011) | full_text | confirmed |
| C-011 | P. Li et al., Nat. Commun. 15, 6433 (2024) | full_text | confirmed |
| C-012 | D. S. Wu et al., Phys. Rev. B 101, 224508 (2020) | full_text | confirmed |
| C-013 | Y. Y. Huang et al., Phys. Rev. B 99, 020502(R) (2019) | full_text | confirmed |
| C-014 | F. K. K. Kirschner et al., Phys. Rev. B 97, 060506(R) (2018) | full_text | confirmed |
| C-015 | M. Smidman et al., Phys. Rev. B 97, 060509(R) (2018) | full_text | confirmed |
| C-016 | D. T. Adroja et al., J. Phys. Soc. Jpn. 87, 124705 (2018) | full_text | confirmed |
| C-017 | T. Wang et al., Sci. China Phys. Mech. Astron. 63, 297412 (2020) | full_text | confirmed |
| C-018 | D. Torsello et al., npj Quantum Mater. 7, 10 (2022) | full_text | confirmed |
| C-019 | E. Piatti et al., Low Temp. Phys. 49, 770 (2023) | full_text | confirmed |
| C-020 | S. Shao et al., Sci. China Phys. Mech. Astron. 66, 287412 (2023) | metadata | unverified |
| C-021 | J. Zeng et al., Chin. Phys. B 34, 087402 (2025) | abstract | confirmed |
| C-022 | X. B. Ma et al., Phys. Rev. B 106, 115114 (2022) | full_text | confirmed |
| C-023 | V. Grinenko et al., Phys. Rev. B 84, 134516 (2011) | full_text | confirmed |
| C-024 | W. Chen et al., Phys. Rev. B 96, 214426 (2017) | metadata | unverified |
| C-025 | A. Palacio-Morales et al., Sci. Adv. 5, eaav6600 (2019) | full_text | confirmed |
| C-026 | S. S. Zhang et al., Phys. Rev. B 101, 100507 (2020) | full_text | confirmed |
| C-027 | S. Zhu et al., Science 367, 189 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions were not opened; sources read in full were read as arXiv copies.
- [30] (C-020) and [37] (C-024) were confirmed as records only; [31] was read as an abstract.
- Peak positions were read from the 300 dpi embedded figures; no raw data were available.
- Why Fig. 4(e) differs from Fig. 4(d) cannot be determined from the paper.
- The raw intensity asymmetry at ±Δtip rests on one spectrum of one defect.
- No exhaustive literature search was made for the novelty statement (A-03).
- Not every one of the 52 references was opened; background references had record checks only.
- Phase 7 was done by a separate agent of the same model.
