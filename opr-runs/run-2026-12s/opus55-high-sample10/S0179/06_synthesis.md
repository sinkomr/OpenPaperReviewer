# Review of "Symmetry-Dependent Polarity Reversal of Bulk Spin-Orbit Torque in Single-Layer MnCoGa"

| | |
|---|---|
| Paper | arXiv:2610.12031, version v1 (8 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-22) |
| Review | standard; 2026-12-22 to 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supporting Information (S1–S7), which the paper cites for the KU method, the field-dependent switching, the DMI, σz and composition-gradient controls, the calculation details and the Weyl points, was not available with the preprint. Claims resting only on it are Cannot Evaluate.

## 1. Summary

The paper reports current-induced switching in single Mn1.6Co1.4Ga layers on GaAs, 3–20 nm thick and capped with 3 nm Al. The switching polarity and the sign of the damping-like torque are opposite in the 3-nm film to those in the 6–20-nm films. A DFT calculation gives an intrinsic spin Hall conductivity that grows with c and keeps its sign. From these the paper concludes that a thickness-dependent lattice-distortion gradient breaks the mirror symmetry and sets the torque polarity. The observations hold: Hx-odd switching with no switching at zero field, a reversed polarity at 3 nm confirmed by two methods, PMA at all thicknesses, and the stated values. The mechanism does not hold. The single most important reason is that the paper's own strain profile, Eq. (3) with its fitted parameters, leaves the 6- and 10-nm films more distorted in their top half, exactly like the 3-nm film, although their torque has the opposite sign; only the slope at the top surface changes sign, and at 6 nm it is nearly zero. In addition, strain is never measured or varied apart from thickness, the reversed film is the least distorted, not the "strongly strained" one, and ordinary alternatives are not tested: interface torques from the dissimilar Al and GaAs interfaces, thermoelectric signals, current shunting in the cap, and extrinsic or Fermi-level effects on the spin Hall source.

**In plain language.** The authors find that a thin magnetic film can be flipped by an electric current, and that the direction of flipping reverses when the film is made thinner than about 5 nm. That finding is well supported. They explain it by the way the crystal is stretched through the film's depth, but their own mathematical model of the stretching does not change in the way the explanation needs, and they never measure the stretching directly. Other ordinary causes, such as the different materials above and below the film, are not ruled out.

## 2. What the paper establishes

- **Switching and its polarity reversal (B-01, B-02, B-03, B-04).** Fig. 2 shows deterministic, Hx-odd switching for 3–20 nm with no switching at Hx = 0, and the AHE has the same sign at every thickness, so the opposite polarity of the 3-nm film is a real reversal of the effective torque. The harmonic Hall data (C-03) give the same sign change independently. Switching ratio and Jc values agree with the figures.
- **Harmonic Hall signals (C-01, C-05, C-06).** The 20-nm raw data have the damping-like symmetry, the field range is far below HK, and for 6–20 nm χDL grows with thickness rather than falling as 1/t.
- **Structure and magnetism (A-01, A-07, A-09, A-10, A-11).** Cube-on-cube epitaxy on GaAs, PMA at every thickness, and Ms and KU values consistent with the figures; the attribution of PMA to tetragonal distortion agrees with established work on Mn–Co–Ga [C-003].
- **Calculations (E-01, E-02, E-05, E-07, E-10).** A consistent set of calculated Ms, KU and SHC for a model Mn1.5Co1.5Ga cell: calculated Ms lies in the measured range, the SHC is a few hundred Ω⁻¹cm⁻¹ and grows with c, and band features at L and X move to EF.
- **Symmetry background (D-01).** The statement that mirror symmetry cancels the net torque in a single layer is standard [C-004].

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed structural mechanism is not supported, and the paper's own strain model does not reverse its asymmetry between 3 and 6 nm (F-06, G-01, G-02, F-02, F-04, F-05, F-07, D-08)

The mechanism rests on Eqs. (3)–(5) (p. 11). Eq. (3) has c(0) = c∞ at the substrate, so the surface is more distorted than the substrate side at every thickness: c(t) − c(0) = +0.52, +0.55, +0.51, +0.41, +0.25 Å for 3–40 nm, computed from the paper's ts = 1.61 nm, tr = 41.4 nm and the c values of Fig. 1(f). Averaged over each half of the film, the top half is more distorted for 3, 6 and 10 nm (+0.24, +0.20, +0.12 Å) and the bottom half only from about 20 nm. This holds for every (ts, tr) pair that fits the data within reading uncertainty. The distortion maximum, at ≈ 5.3 nm from the substrate, lies in the top half of the 6- and 10-nm films. So the statement that a negative gradient "indicates that the larger lattice distortion shifts toward the substrate interface" is contradicted by the model itself (F-04). The surface gradient that the paper uses is +0.046 Å/nm at 3 nm but only −0.005 Å/nm at 6 nm, where χDL is as large as at 10 nm, and its 6-nm sign flips for about 10% of acceptable fit parameters (F-03). No calculation links a depth profile of SHC to a torque sign (F-05). The fit itself has four parameters for five points, ts lies below the thinnest film, and the profile is assumed rather than measured (F-02). Outside the model, SOT and c are correlated only through thickness, and the SOT is not a single-valued function of c (D-08). The tier-3 claim that lattice-distortion-induced symmetry breaking sets the polarity (F-06), the gradient as "the key parameter" (F-07), and the significance claims built on it (G-01, G-02) therefore do not stand. What survives is the observation that polarity and average lattice constant both change with thickness.

Would resolve it: a measured depth profile of c or c/a; a drift-diffusion torque calculation from SHC(z) compared with χDL; and, most directly, a thickness series with a different or symmetric top interface, plus films of one thickness grown at different strain.

### 3.2 Major

#### I-2: Strain is inferred from c alone and never varied apart from thickness; the reversed film is the least distorted (F-09, A-06; A-13 Minor)

The in-plane lattice constant is not measured for any film (A-04, A-05), so neither the strain state nor c/a is known, and an intrinsically tetragonal Mn-rich phase is not separated from epitaxial strain. The rise of c from 3 to 10 nm is called strain accumulation without strain data, opposite to the usual trend and to the Mn–Co–Ga films of [C-003], where c/a is largest in the thinnest film (A-06). The abstract calls the 3-nm regime "strongly strained", but the 3-nm film has the smallest c (6.06 Å), and the paper's own text says strain accumulates from 3 to 10 nm (A-13, Contradicted; Minor, because the mechanism of p. 11 does not use the descriptor). Since only thickness is varied, "lattice strain-controlled reversal" holds only as a thickness-controlled reversal (F-09). Would resolve it: reciprocal-space maps giving a and c for each thickness, and SOT measured on films of one thickness at different strain.

#### I-3: The fixed sign of the SHC is shown only for one unstated component of the intrinsic SHC of an idealized cell (F-01, E-08, F-08)

The argument that the reversal "does not originate from a sign change of the SHC" rests on Fig. 4(b): four c values, a = 5.77 Å fixed, Mn1.5Co1.5Ga, nominal EF, tensor component and magnetization direction unstated. The circled band features cross EF exactly in this c range (Fig. 4c–f), where the SHC is most sensitive to EF ("Fermi level positioning is critical to the total value of SHC" [C-006]), and the films differ in composition, disorder and strain state. Extrinsic contributions are not considered, although the paper says the 3-nm film is the most disordered. The narrower statement that stands is that the computed intrinsic SHC of the model cell does not change sign with c. Would resolve it: σ^y_zx with m ∥ z against energy for each c, and an estimate of extrinsic terms for the 3-nm film.

#### I-4: The bulk origin of the torque is not separated from interface, thermoelectric and current-partition effects (C-07)

A net damping-like torque without a heavy metal is established. Its bulk origin rests on the growth of χDL and ξDL with thickness, but (i) Eq. (1) omits the planar-Hall term of [C-001]; (ii) anomalous Nernst signals from a vertical temperature gradient have the damping-like signature and can inflate it [C-002], and Co2MnGa has a large ANE [C-011]; (iii) the 3-nm Al cap, if partly metallic, carries a thickness-dependent share of the current (a speculative estimate gives normalization factors of ≈ 6 at 3 nm and ≈ 1.8 at 20 nm, ranging to 1 for a fully oxidized cap), and J is not defined; (iv) the top (Al) and bottom (GaAs) interfaces differ in every film, and in single layers each surface carries a torque, so only their difference survives [C-004]. An interface term ∝ 1/t of opposite sign is a direct alternative for the 3-nm sign and is not tested. Without a resistivity, ξDL ≈ 0.33 at 20 nm cannot be checked against the bound σSH·ρ, which needs ρ ≥ 250 µΩ·cm for the computed SHC (500 µΩ·cm if the SHC is in charge-equivalent units; the paper gives no ħ/e factor). Would resolve it: RP/RA and thermoelectric separation, resistivities and the J definition, and a thickness series with a changed top interface.

## 4. Minor and cosmetic points

- ξDL at 20 nm is 0.303 in the text but 0.33 in Fig. 3(d), from Eq. (2) and from the paper's own ξDL/t × t (C-04, Contradicted).
- The abstract calls the 3-nm regime "strongly strained", but the 3-nm film has the smallest c and, by p. 4, the least accumulated strain (A-13, Contradicted); the descriptor should change, and no conclusion depends on it.
- The 3- and 6-nm c values come from broad shoulders on the substrate tail and carry no uncertainty (A-03); the 3-nm film shows no visible (002) peak (A-02); "high crystalline order" is not quantified (A-08).
- Tetragonal distortion and in-plane compressive strain are inferred without the in-plane lattice constant (A-04, A-05); KU is not a single function of c (A-12).
- DFT-to-experiment comparisons: KU off by a factor of 2 at 3 nm and 1.7 at 40 nm (E-04); the 3-nm Ms deficit attributed to unmeasured disorder (E-03).
- The DMI, σz and reversed-gradient controls are only in S3–S5 (D-02, D-03, D-05); the composition argument does not cover thickness-dependent intermixing (D-04); disorder at 3 nm is asserted, not measured (D-06); "suppression" of the SOT at 40 nm is not measured, and the 40-nm current sweep stops below the 20-nm Jc (D-07).
- The topological origin of the SHC, the band shifts and the Weyl points are only in S7 (E-06, E-09, E-12); the attribution of the SHC enhancement is not supported by a decomposition (E-13).
- [38] concerns 5d oxides, not Heusler compounds (E-11); [26]–[28] concern Mn2CoAl and Mn2CoGa, not Co2MnGa (E-14, Cosmetic; [22] would support the statement).
- DL dominance over FL is shown only for 20 nm, without χFL values (C-02); χDL magnitudes lack PHE, thermoelectric and shunting corrections (C-03).
- The gradient sign at 6 nm is marginal (F-03).
- The SR of the 6-nm film is ≈ 27% in Fig. 2(f) but ≈ 17% in Fig. 2(c); the field used for Fig. 2(f) is not stated.
- The current direction relative to the crystal axes is not stated; in Co2MnGa the self-induced SOT reverses between axes [C-005].
- The title of [33] in the reference list ("Mn1+xCo1−xAl") differs from the record ("Mn1+xCo2−xAl"); [19] lacks an article number; SHC units lack ħ/e.

## 6. References

Deep-dives were written for [37], [33], [38], [26], [27], [28], [32], [23], [22] and for two sources the review brings in (Avci et al. 2014; Wang et al. 2019). [37] supports Eq. (1) only in its PHE-free limit (supports in part). [32] supports distortion-induced PMA in Mn–Co–Ga but measures a and c and finds the opposite thickness trend of distortion (supports in part). [38] gives the Fermi-level rule for 5d oxides, not Heusler compounds (supports in part). [26], [27] and [28] do not support the Co2MnGa statement they are cited for ([28] read as an abstract in Phase 7). [33] was read only as an abstract, which does not show the 1/t dependence it is cited for (could not access). [23] and [22] support their uses. All 37 records with DOIs match their bibliographic data; [24] carries a correction and [26] an erratum, neither affecting the use made of them.

## 7. Methods

- Structure (Topic 1): sound for orientation and epitaxy; strain is not measured.
- Harmonic Hall (Topic 2): field range and symmetry sound; PHE and thermoelectric corrections missing.
- Current normalization (Topic 3): J undefined in a stack with a possibly metallic cap; no resistivities.
- Switching (Topic 4): the core protocol is sound (Hx-odd, zero-field null, AHE sign check); one film per thickness, orientation unstated.
- DFT (Topic 5): internally consistent; component, EF dependence and strain state of the cell unstated.
- Strain profile (Topic 6): assumed form, weakly constrained parameters, and an asymmetry that does not reverse as the mechanism needs.
- Controls (Topic 7): interface torques and thermoelectric signals not tested; key exclusions in missing S3–S5.
- Uncertainty and availability (Topic 8): error bars only on Fig. 3(d); no data statement; Supporting Information not supplied.

## 8. What would settle the open questions

1. **(Resolves I-1 and I-2.)** SOT sign measured on (a) a thickness series with a different or symmetric top interface and (b) films of one thickness grown at different, measured strain. This separates the structural mechanism from interface torques and from thickness itself.
2. **(Resolves I-1.)** A measured depth profile of c or c/a (cross-sectional TEM strain mapping) and a drift-diffusion torque calculation from SHC(z) for each thickness.
3. **(Resolves I-2.)** Reciprocal-space maps giving a, c and uncertainties for every thickness.
4. **(Resolves I-3.)** σ^y_zx (m ∥ z) against energy within ±0.2 eV of EF for each c, with the cell's a set to the measured value; an estimate of extrinsic terms.
5. **(Resolves I-4.)** RP/RA and corrected HDL; thermoelectric separation; resistivities of film and cap and the J definition.
6. A second 3-nm film and a 4–5-nm film; harmonic Hall data for 40 nm; the Supporting Information S1–S7.

The smallest set that would resolve the Critical issue is items 1 and 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-07: bulk SOT realized in single-layer MCG | established in part |
| F-09: lattice strain-controlled reversal of SOT polarity | established in part |
| B-01: switching 3–20 nm with polarity reversed between ultrathin and thicker films | established |
| E-05: sizable intrinsic SHC from first principles | established |
| E-08: SHC enhanced by tetragonal distortion without changing sign | established in part |
| F-01: reversal not from a sign change of the SHC | established in part |
| F-06: reversal from lattice-distortion-induced symmetry breaking | not established |
| G-01: strain-controlled structural symmetry as an additional degree of freedom | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth and capping | 1 | Supported | none | High |
| A-02 | Clear (002) and (004) peaks | 1 | Partially Supported | Minor | High |
| A-03 | c versus thickness | 1 | Partially Supported | Minor | Medium |
| A-04 | Tetragonal distortion | 1 | Partially Supported | Minor | Medium |
| A-05 | Mismatch-driven in-plane compression | 2 | Partially Supported | Minor | Medium |
| A-06 | Strain accumulation, then relaxation | 2 | Unsupported | Major | Medium |
| A-07 | Epitaxial relationship | 1 | Supported | none | High |
| A-08 | High crystalline order | 1 | Partially Supported | Minor | High |
| A-09 | PMA at all thicknesses | 1 | Supported | none | High |
| A-10 | PMA from tetragonal distortion | 1 | Supported | none | Medium |
| A-11 | Ms and KU values | 1 | Supported | none | Medium |
| A-12 | KU tracks strain relaxation | 1 | Partially Supported | Minor | Medium |
| A-13 | "Strongly strained" ultrathin regime | 1 | Contradicted | Minor | Medium |
| B-01 | Switching 3–20 nm with reversed polarity at 3 nm | 2 | Supported | none | Medium |
| B-02 | No switching at 40 nm | 1 | Supported | none | High |
| B-03 | Effective SOT sign depends on thickness | 2 | Supported | none | Medium |
| B-04 | Switching ratio and Jc | 1 | Supported | none | Medium |
| C-01 | Parabolic V1ω, linear V2ω | 1 | Supported | none | High |
| C-02 | DL dominates FL | 1 | Partially Supported | Minor | Medium |
| C-03 | χDL values and sign | 2 | Partially Supported | Minor | Medium |
| C-04 | ξDL from −0.042 to 0.303 | 1 | Contradicted | Minor | High |
| C-05 | ξDL/t values | 1 | Supported | none | High |
| C-06 | Contrast with the 1/t dependence of bilayers | 1 | Supported | none | Medium |
| C-07 | Bulk SOT realized | 2 | Partially Supported | Major | Medium |
| D-01 | Mirror symmetry cancels the net SOT | 1 | Supported | none | High |
| D-02 | DMI excluded | 2 | Cannot Evaluate | Minor | Low |
| D-03 | Out-of-plane spin polarization negligible | 2 | Cannot Evaluate | Minor | Low |
| D-04 | Thickness dependence rules out composition gradients | 2 | Unsupported | Minor | Medium |
| D-05 | Reversed Mn gradient leaves switching unchanged | 2 | Cannot Evaluate | Minor | Low |
| D-06 | Stronger disorder at 3 nm, better order at 6–20 nm | 1 | Unsupported | Minor | High |
| D-07 | Relaxation at 40 nm suppresses the bulk SOT | 2 | Unsupported | Minor | High |
| D-08 | Bulk SOT related to lattice distortion | 2 | Partially Supported | Major | Medium |
| E-01 | Model cell | 1 | Supported | none | Medium |
| E-02 | Calculated Ms within the experimental range | 1 | Supported | none | High |
| E-03 | Disorder explains the Ms discrepancy at 3 nm | 1 | Unsupported | Minor | Medium |
| E-04 | KU agrees in magnitude and evolution | 1 | Partially Supported | Minor | High |
| E-05 | Sizable intrinsic SHC | 2 | Supported | none | Medium |
| E-06 | Originating from topological band structure | 2 | Cannot Evaluate | Minor | Low |
| E-07 | SHC values | 1 | Supported | none | High |
| E-08 | SHC enhanced by distortion without changing sign | 2 | Partially Supported | Major | Medium |
| E-09 | Band shifts with distortion | 1 | Cannot Evaluate | Minor | Low |
| E-10 | Fermi level crosses t2g/eg features at L and X | 1 | Supported | none | Medium |
| E-11 | Fermi-level design rule "in Heusler compounds" [38] | 1 | Partially Supported | Minor | High |
| E-12 | Weyl points near EF | 2 | Cannot Evaluate | Minor | Low |
| E-13 | Band reconstruction and Weyl points enhance the SHC | 2 | Unsupported | Minor | Medium |
| E-14 | Co2MnGa Weyl SHE [26–28] | 1 | Unsupported | Cosmetic | High |
| F-01 | The reversal is not a sign change of the SHC | 2 | Partially Supported | Major | Medium |
| F-02 | Phenomenological profile and its fit | 2 | Partially Supported | Major | High |
| F-03 | Gradient positive at 3 nm, negative for thicker films | 2 | Partially Supported | Minor | High |
| F-04 | Reversal of the structural asymmetry | 2 | Contradicted | Major | High |
| F-05 | Spin-current generation moves from top to bottom | 3 | Unsupported | Major | Medium |
| F-06 | Reversal from lattice-distortion-induced symmetry breaking | 3 | Unsupported | Critical | Medium |
| F-07 | The distortion gradient is the key parameter | 3 | Unsupported | Major | Medium |
| F-08 | Polarity set by symmetry-dependent conversion, not SHE alone | 2 | Partially Supported | Major | Medium |
| F-09 | Lattice strain-controlled reversal | 2 | Partially Supported | Major | Medium |
| G-01 | Strain-controlled symmetry as an additional degree of freedom | 2 | Unsupported | Critical | Medium |
| G-02 | A general strategy | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hayashi et al., PRB 89, 144425 (2014) [37] | full_text | confirmed |
| C-002 | Avci et al., PRB 90, 224427 (2014) | full_text | confirmed |
| C-003 | Kubota et al., PRMaterials 6, 044405 (2022) [32] | full_text | confirmed |
| C-004 | Wang et al., Nat. Nanotechnol. 14, 819 (2019) | full_text | corrected |
| C-005 | Aoki et al., Nano Lett. 23, 6951 (2023) [23] | abstract | confirmed |
| C-006 | Jadaun et al., PNAS 117, 11878 (2020) [38] | full_text | confirmed |
| C-007 | Ouardi et al., PRL 110, 100401 (2013) [26] | abstract | confirmed |
| C-008 | Xu et al., pss RRL 18, 2300499 (2024) [27] | abstract | confirmed |
| C-009 | Shahi et al., PRB 106, 245137 (2022) [28] | abstract | confirmed |
| C-010 | Qin et al., APL 124, 202406 (2024) [33] | abstract | confirmed |
| C-011 | Leiva et al., PRB 103, L041114 (2021) [22] | full_text | confirmed |

C-009 was read as an abstract in Phase 7 (arXiv:2210.07668); it concerns the anomalous Hall effect of Mn2CoAl. C-004 was corrected in Phase 7: F-06 had said single-layer torques arise whenever the surfaces differ; the source shows that a net torque is then allowed, and that it was small in its own asymmetric controls. No source the review relies on remains unverified.

## Appendix C: Limits of this review

- The Supporting Information S1–S7 was not available (no ancillary files on arXiv; no published version). D-02, D-03, D-05, E-06, E-09 and E-12 are Cannot Evaluate, and A-11, B-01, E-01, E-05, E-07, E-08 lean partly on missing material.
- Values were read off the figure images (embedded at 300 ppi), with the reading uncertainties stated; no raw data were available.
- The strain-profile calculations in I-1 use c values read off Fig. 1(f); c0 and c∞ are not reported in the paper and were refitted. The top-versus-bottom ordering held over every (ts, tr) pair consistent with the data within reading uncertainty; the sign of the surface gradient did not at 6 nm (F-03), nor at 3 nm for fits with an unphysical c∞ below 5 Å.
- The Al-cap shunting estimate in C-03 and I-4 uses assumed resistivities and cap oxidation; the paper gives neither.
- [33], [23], [26], [27] and [28] were read as abstracts only. [12], [13], [18], [19] and [25], cited by the paper for background, were not opened, and the review relies on none of them.
- Only the main text of the paper was reviewed; the review did not attempt to reproduce the DFT calculations.
