# Review of "Topological character of the antiferromagnetic EuMg2Bi2"

| | |
|---|---|
| Paper | arXiv:2512.19906v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines bulk characterization, ARPES and DFT+U calculations and concludes that EuMg2Bi2 is a strong topological insulator, with metallic surface states, and that a calculation confirms the reported anomalous Hall effect. The measurements of the ordering temperature and of hole-like bands at the zone centre hold up, as does the roughly 0.1 eV offset of the Fermi level. The topological classification is a prediction of one PBE+U calculation with a 13 meV gap; the paper's own Ref. 23 obtained a 0.5 eV semiconductor with a hybrid functional, and the measurements cannot decide between them. Several figures and numbers are also wrong or mislabelled, including the susceptibility scale, the spin-orbit labels of Fig. 7 and the momentum axes of the side-face ARPES.

**In plain language.** The authors measured how this magnetic crystal behaves and how its electrons move, and computed whether it belongs to a special class of "topological" materials. The magnetic transition and the electron bands they see are believable. The special classification rests on a computer prediction that a more refined method has been reported not to reproduce, and the experiment cannot check it.

## 2. What the paper establishes

- Antiferromagnetic ordering at 6.7 K, seen in three bulk probes (B-01, B-02, B-06, B-08), with the moment direction taken from neutron work (B-10).
- Phonons computed without imaginary modes, with the expected mass separation and symmetry labels (A-03, A-04, A-05).
- Steep, approximately linear hole-like bands and a small hole Fermi surface of radius about 0.12 inverse angstrom in the paramagnetic state (C-02, C-03, C-04, C-06), reproduced qualitatively by the calculations (C-09).
- A Fermi level about 0.1 eV below the calculated one (D-07), consistent with quantum-oscillation work, and the correct statement that this puts the predicted surface crossing out of ARPES reach (E-07).
- Calculations in which the Eu 4f treatment barely affects the bands near the Fermi level (D-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The strong-topological-insulator classification is a functional-dependent prediction (E-02, D-06)

The band inversion and the index come from PBE+U with U - J = 4.25 eV, and the remaining gap is 13 meV, with no convergence or functional test. Ref. 23, which the paper cites only for Hall data, used HSE06+U and found a direct gap of about 0.5 eV in the antiferromagnetic state; it reports no invariant [C-001]. A preprint posted later (August 2026) finds the compound non-trivial in GGA and trivial in HSE [C-007]. Earlier GGA+U work agrees with the paper [C-005]. ARPES cannot tell the two apart, because a hole-doped trivial semiconductor also shows hole bands at Gamma. The supportable statement is that PBE+U predicts a non-trivial index. A hybrid or GW calculation for this structure, or ARPES of the unoccupied states after electron doping, would decide it.

#### I-2: The surface-state consequence is not matched to the antiferromagnet (E-05)

Strong and weak Z2 indices from six planes assume time-reversal symmetry. Fig. 8 has more than 20 Wannier-centre tracks, so it appears to be the model that contains the Eu moments, where time reversal is broken; in that case only the combined time-reversal and half-translation index on the kz = 0 plane is defined [C-008]. Fig. 8(e) shows a winding on that plane, so a non-trivial antiferromagnetic index survives within PBE+U; the strong and weak labels are a Minor point (E-01). If Fig. 8 is a nonmagnetic calculation instead, it describes the paramagnet and not the antiferromagnet of the title. The statement that metallic surface states appear on every surface also fails in general for an antiferromagnetic topological insulator, whose symmetry-breaking surfaces, here likely including (001), are generically gapped [C-008]. Naming the model and computing surfaces for the ordered state would resolve both.

#### I-3: The anomalous Hall calculation shows less than "confirmation" (F-04, F-06)

The field enters as a spin-dependent on-site term whose size is not given. A bare Zeeman splitting at 4 T is 0.46 meV, while Fig. 10's inset shows tens of meV. No value is compared with experiment, and near the measured Fermi level the 4 T curve varies between about 25 and 145 per ohm cm, against a measured value near 50 [C-001]. Band spin splitting from the Eu exchange field is already the mechanism of Ref. 23, so it is not an addition to it. The supportable statement is that a spin-split model gives an anomalous Hall conductivity of the measured order. Stating the splitting, separating exchange from Zeeman terms and evaluating at the measured Fermi level would settle it.

## 4. Minor and cosmetic points

Data and numbers:

- The 9 T susceptibility corresponds to about 2.1 uB per Eu at 2 K, against the 7 uB the text quotes; the scale is low by about 3.3 times (B-05). The heat capacity peak is about 3.5 times below published values and the 2 to 7 K range holds about a fifth of R ln 8 (B-03); above TN it agrees roughly with Ref. 42, so one sample-mass error would not explain it. The transition temperature is unaffected, but both scales should be rechecked before anyone uses them.
- The resistivity is about a tenth of that in Refs. 21 and 23, unexplained (B-09).
- The high field is 9 T in the caption and 8 T in the legend (B-04).
- The measured Eu 4f peak (about 0.85 eV) does not match the calculated 1.5 to 2.1 eV (D-02).
- The Bi 6p spin-orbit constant is given as 165 meV; the bulk value is 1.5 eV (D-03).
- The XRD values lack uncertainties and equal literature values quoted by Ref. 21 (A-01).

Figures and text:

- Fig. 7's "with SOC" and "without SOC" labels are swapped (D-05).
- In Figs. S3 to S5 the repeat of 0.80 inverse angstrom equals 2π/c, so the A and K labels appear interchanged (C-10, C-11).
- Suppression under perpendicular polarization indicates even, not "antisymmetric", states in the stated geometry (C-12).
- Circular dichroism is not quantified and does not by itself show an orbital moment (C-13, C-14).
- Table I omits the activity of two modes (A-06); the text calls the Eu 5s feature 5p (C-01).
- Fig. S2 contradicts the remark that the bands depend strongly on moment direction (B-13).
- Ref. 42 contains no Hall calculation (F-05); no cited work covers EuZn2As2 (D-08); Ref. 22 could not be read (D-10).
- The agreement with DFT is qualitative (C-08); the inner band's maximum and kz dispersion are not shown (C-05, C-07).
- The 13 meV gap has no convergence test (D-04); the zero-field AHC is not zero at all energies, which symmetry requires (F-03).

## 6. References

Refs. 17, 18, 21, 50 and 55 support the uses made of them. Ref. 23 supports what it is cited for, and also reports a semiconducting HSE06 band structure that the paper does not discuss. Ref. 42 does not contain the anomalous Hall result attributed to it. Ref. 63 supports the dichroism inference only for surface bands. Refs. 6, 10 and 53 concern EuCd2As2 only. Ref. 22 could not be read.

The heat capacity and susceptibility panels look the same as Fig. 1d of Ref. 21, an earlier preprint with overlapping authors. The paper does not say whether they are the same data. The two resistivity curves differ.

## 7. Methods

Bulk probes locate the transition well, but their absolute scales and sample information are lacking. ARPES raw data are good enough for the qualitative hole-band result; there are no fits, no kz assignment and no geometry diagram. The calculations are described in reasonable detail for the bulk bands but not for which model produced the invariant, surface states and Hall curves. There is no data or code statement.

## 8. What would settle the open questions

1. Hybrid-functional or GW gap and invariant for the experimental structure (smallest set for I-1, together with item 2).
2. A statement of the model behind Figs. 8 to 10, and the symmetry-appropriate index.
3. Electron-doped or time-resolved ARPES of the states above E_F.
4. Surface calculations for the ordered state on (001) and a side face.
5. Splitting energies in the Hall model, a zero-field null and k-mesh convergence.
6. Sample masses, Curie-Weiss fit and entropy integral; resistivity geometry.
7. Corrected labels in Figs. 7 and S3 to S5, and a geometry sketch.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: antiferromagnetic order confirmed | established |
| C-02: linearly dispersive hole bands near E_F | established |
| C-09: theory reproduces the observations | established |
| D-07: Fermi level shifted about 0.1 eV | established |
| E-02: strong topological insulator | established in part |
| E-05: metallic surface states on any surface | established in part |
| F-04: Hall calculation confirms observations | established in part |
| F-06: Hall effect from field-induced spin splitting | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice parameters from powder XRD | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Calculated structure close to experiment | 1 | Supported | none | High |
| A-03 | Dynamical stability | 1 | Supported | none | High |
| A-04 | Mass-separated phonon groups | 1 | Supported | none | High |
| A-05 | Raman and infrared activity | 1 | Supported | none | High |
| A-06 | Table I activity column | 1 | Contradicted | Cosmetic | High |
| B-01 | AF order at 6.7 K | 1 | Supported | none | High |
| B-02 | Second-order transition | 1 | Supported | none | High |
| B-03 | Absolute heat capacity and its units | 1 | Contradicted | Minor | High |
| B-04 | High-field heat capacity: 8 T or 9 T | 1 | Contradicted | Minor | High |
| B-05 | Absolute magnetic susceptibility | 1 | Contradicted | Minor | High |
| B-06 | Field suppresses the anomaly | 1 | Supported | none | High |
| B-07 | Metallic resistivity | 1 | Supported | none | High |
| B-08 | Resistivity anomaly at TN | 1 | Supported | none | High |
| B-09 | Resistivity values | 1 | Cannot Evaluate | Minor | Medium |
| B-10 | Moments in the ab plane | 1 | Supported | none | High |
| B-11 | Ordered moment 5.3 uB | 1 | Supported | none | High |
| B-12 | Calculated moment | 1 | Supported | none | Medium |
| B-13 | Dependence on moment direction | 1 | Contradicted | Minor | High |
| B-14 | AF below FM in energy | 1 | Supported | none | Medium |
| C-01 | Core-level assignments | 1 | Contradicted | Cosmetic | High |
| C-02 | Linear hole bands dominate near E_F | 1 | Supported | none | High |
| C-03 | Small hole pocket | 1 | Supported | none | High |
| C-04 | Fermi wavevector | 1 | Supported | none | High |
| C-05 | Inner band top below E_F | 1 | Partially Supported | Minor | Medium |
| C-06 | Outer band has weak kz dispersion | 1 | Supported | none | Medium |
| C-07 | Inner band disperses with kz | 1 | Unsupported | Minor | Medium |
| C-08 | Agreement of ARPES with DFT | 2 | Partially Supported | Minor | High |
| C-09 | Theory reproduces the hole bands | 2 | Supported | none | Medium |
| C-10 | (100) Brillouin zone and periodicity | 1 | Contradicted | Minor | High |
| C-11 | Isotropy on the side face | 2 | Partially Supported | Minor | Medium |
| C-12 | Parity from linear polarization | 2 | Contradicted | Minor | Medium |
| C-13 | Circular dichroism and orbital moment | 1 | Cannot Evaluate | Minor | Medium |
| C-14 | Dichroism implies orbital angular momentum | 2 | Unsupported | Minor | Medium |
| D-01 | f in valence leaves bands near E_F unchanged | 1 | Supported | none | High |
| D-02 | Eu 4f position reproduced | 2 | Contradicted | Minor | Medium |
| D-03 | Bi p spin-orbit strength | 1 | Contradicted | Minor | High |
| D-04 | Gap survives spin-orbit coupling | 2 | Partially Supported | Minor | Medium |
| D-05 | SOC labels in Fig. 7 | 1 | Contradicted | Minor | High |
| D-06 | SOC-induced band inversion | 2 | Partially Supported | Major | Medium |
| D-07 | Experimental E_F shift | 2 | Supported | none | High |
| D-08 | Same discrepancy in EuCd2As2 and EuZn2As2 | 1 | Partially Supported | Minor | Medium |
| D-09 | Orbital character of band edges | 1 | Supported | none | High |
| D-10 | Earlier study says gap closes | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Z2 = (1;000) from Wannier charge centres | 2 | Partially Supported | Minor | Medium |
| E-02 | EuMg2Bi2 is a strong topological insulator | 2 | Partially Supported | Major | Medium |
| E-03 | Agreement with the initial study | 1 | Supported | none | High |
| E-04 | Similar prediction for SmMg2Bi2 | 1 | Supported | none | High |
| E-05 | Metallic surface states on any surface | 2 | Partially Supported | Major | Medium |
| E-06 | Calculated surface states | 1 | Supported | none | Medium |
| E-07 | ARPES cannot test the prediction | 1 | Supported | none | High |
| E-08 | Potassium dosing used for EuCd2As2 | 1 | Supported | none | High |
| F-01 | Measured anomalous Hall value | 1 | Supported | none | Medium |
| F-02 | Kondo's interpretation | 1 | Supported | none | High |
| F-03 | Calculated AHC grows with field | 2 | Partially Supported | Minor | Medium |
| F-04 | AHC calculation confirms observations | 2 | Partially Supported | Major | Medium |
| F-05 | AHC peak attributed to Ref. 42 | 1 | Contradicted | Minor | High |
| F-06 | AHC from band spin splitting | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kondo et al., Field-tunable Weyl points and large anomalous Hall effect in the degenerate magnetic semiconductor EuMg2Bi2, Phys. Rev. B 107, L121112 (2023) | full_text | corrected |
| C-002 | Pakhira, Tanatar, Johnston, Magnetic, thermal, and electronic-transport properties of EuMg2Bi2 single crystals, Phys. Rev. B 101, 214407 (2020) | full_text | confirmed |
| C-003 | Ramirez, Gallagher, Baumbach, Siegrist, Synthesis and characterization of the divalent samarium Zintl-phases SmMg2Bi2 and SmMg2Sb2, J. Solid State Chem. 231, 217 (2015) | full_text | confirmed |
| C-004 | Pakhira et al., Zero-field magnetic ground state of EuMg2Bi2, Phys. Rev. B 103, 024408 (2021) | full_text | confirmed |
| C-005 | Marshall et al., Magnetic and electronic structures of antiferromagnetic topological material candidate EuMg2Bi2, J. Appl. Phys. 129, 035106 (2021) | full_text | confirmed |
| C-006 | Kabir et al., Observation of multiple Dirac states in a magnetic topological material EuMg2Bi2 (2019) | full_text | confirmed |
| C-007 | Facca, Gong, Fakhredine, Autieri, Shokri, Revisiting the topological properties of XMg2Bi2 (X = Ca, Sr, Ba, Yb and Eu) (2026) | full_text | confirmed |
| C-008 | Mong, Essin, Moore, Antiferromagnetic topological insulators, Phys. Rev. B 81, 245209 (2010) | full_text | confirmed |
| C-009 | Damascelli, Hussain, Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |
| C-010 | Park, Kim, Rhim, Han, Orbital Rashba effect and its detection by circular dichroism angle-resolved photoemission spectroscopy, Phys. Rev. B 85, 195401 (2012) | full_text | confirmed |
| C-011 | Li et al., Localized Wannier function based tight-binding models for two-dimensional allotropes of bismuth (2021) | full_text | confirmed |
| C-012 | Nelson et al., Revealing the EuCd2As2 semiconducting band gap via n-type La-doping, Chem. Mater. 36, 7623 (2024) | full_text | confirmed |
| C-013 | Kundu et al., Electronic and magnetic properties of the topological semimetal SmMg2Bi2, Phys. Rev. B 106, 245131 (2022) | full_text | confirmed |
| C-014 | Choudhury, Mohanta, Maitra, Interplay of magnetism and band topology in Eu1-xCaxMg2Bi2, Comput. Mater. Sci. 230, 112493 (2023) | full_text | confirmed |
| C-015 | Wang et al., Magnetic topological Dirac semimetal transition driven by SOC in EuMg2Bi2, Chinese Phys. Lett. 41, 017101 (2024) | metadata | unverified |
| C-016 | Ma et al., Spin fluctuation induced Weyl semimetal state in the paramagnetic phase of EuCd2As2, Sci. Adv. 5, eaaw4718 (2019) | full_text | confirmed |
| C-017 | Cao et al., Giant nonlinear anomalous Hall effect induced by spin-dependent band structure evolution, Phys. Rev. Res. 4, 023100 (2022) | full_text | confirmed |
| C-018 | Jo et al., Manipulating magnetism in the topological semimetal EuCd2As2, Phys. Rev. B 101, 140402 (2020) | full_text | confirmed |
| C-019 | Ma et al., Emergence of nontrivial low-energy Dirac fermions in antiferromagnetic EuCd2As2, Adv. Mater. 32, 1907565 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Ref. 22 (C-015) and Ref. 9 (C-019) were not read; their publisher or repository pages were refused by the session network and no open copy was found.
- Most sources were read as preprints or repository manuscripts, including Refs. 17, 23 and 42, on which findings rest.
- C-007 is an unrefereed preprint posted after the paper; I-1 does not depend on it alone.
- No raw data, code or input files are available. Values read from plots carry the reading uncertainties stated; the heat-capacity entropy estimate uses points read by eye.
- The statement that Fig. 8 uses the magnetic model is an inference from the number of tracks.
- The Bi spin-orbit value is taken from a paper quoting Liu and Allen (1995), which was not opened.
