# Review of "Direct real-space imaging of sign-reversal superconducting state by scanning Josephson tunneling"

| | |
|---|---|
| Paper | arXiv:2610.38421v1 |
| Notices on the paper | none found (arXiv abstract page, v1 only, checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

Citation verification: all

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the Josephson conductance gJ between a Pb-coated tip and monolayer Fe(Te,Se)/SrTiO3 and finds a modulation with half the chalcogen lattice period whose minima, close to zero, run along the next-nearest-neighbour Fe–Fe (diagonal mirror, md) lines (C-02, C-06). Because gJ ∝ |Ic|² and a pairing state odd under the diagonal mirror must give Ic = 0 on those lines, the authors conclude that the pairing is odd under σd and even under σv, consistent with the proposed nodeless d-wave (B2g) state and not with plain s-wave (D-01, D-05, D-09, D-10). The observation is well documented: it is repeated at a second, out-of-gap setpoint and with a second tip, absent in bulk Fe(Te,Se) and Pb/Si(111), and the method gives the expected pattern in Bi2Sr2CaCu2O8+δ (C-07, E-03 to E-06); an independent concurrent preprint reports the same pattern in FeSe/SrTiO3 [C-010]. What does not hold as stated is the strength of the conclusion: the exclusion of extended s± rests on one crude model (D-06), and the title and conclusion describe a sign reversal as directly imaged and "precise" when the measurement is sign-blind and the sign reversal is inferred (D-11, D-12). The single most important reason is that gJ measures |Ic|², so the sign structure follows only via a symmetry argument plus the exclusion of alternatives, one of which is model-dependent.

**In plain language.** The authors use a superconducting needle to measure, atom by atom, how easily pairs of electrons tunnel into a one-atom-thick iron-based superconductor. They find lines inside each crystal cell where the pair tunneling almost vanishes. Such lines are what one expects if the superconducting wave changes sign between different groups of electrons in a d-wave-like way, and they are not expected for the simplest kind of superconductor. The measurement itself cannot see signs, so the sign change is a strong inference rather than a direct picture, and one competing sign-changing state is argued against with a simplified model only.

## 2. What the paper establishes

- **Sample and spectroscopy.** One-unit-cell Fe(Te,Se) films with a full gap above 10 meV, closing near 58 K, and only electron pockets (A-01 to A-05).
- **A working SJTM measurement in the phase-diffusive regime** (B-01 to B-03, B-06): Josephson current maximum and zero-bias gJ peak, Im ∝ gJ, tip gap 0.92 meV.
- **The observation.** gJ is maximal at Fe–Fe bond midpoints and nearly zero on atoms (C-01); it is modulated with half the Te/Se period, 2Q in the Fourier transform where the topography shows Q (C-02, C-03, C-05); its minima lie along the md lines (C-06), are near zero after a small background subtraction (C-10), and are on a scale (0.13 nm) far below the coherence length (C-11).
- **Robustness and controls done well.** Repeat at 14 mV/80 nA outside the gap, second tip, site spectra and bias-dependent maps excluding a junction-conductance artefact (C-07, C-08); null controls on bulk Fe(Te,Se) and Pb/Si(111) (E-03, E-04); a positive control on BSCCO giving the dx²−y² pattern predicted by C-001 and later reproduced independently [C-011] (E-05, E-06). The same pattern in FeSe/SrTiO3 (E-01) agrees with the independent report [C-010].
- **The symmetry inference.** The zero lines are required by σd-odd pairing and finite gJ on σv lines excludes σv-odd pairing (D-01, D-02, D-04, B-05); plain s-wave cannot produce them (D-05). Together with the full gap, this is consistent with, and among the candidates considered most compatible with, the nodeless d-wave state (D-03, D-09, D-10).
- **Methodological contribution.** An in-situ, fabrication-free interference probe with sub-unit-cell resolution (F-03, F-04, F-05), apparently first reported here, concurrently with C-010 (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### 3.2.1 Extended s± is disfavoured, not excluded (D-06; bears on D-10)

The paper argues that s± (A1g) is "highly unlikely" to give the zero lines (SM p. 21). By symmetry, A1g does not require zeros on md but permits them; the paper's claim that a uniform component must be present is a plausibility argument (SM p. 18). The model calculation (fig. S15) uses the five-orbital FeSe/SrTiO3 tight-binding model, hydrogen-like Fe 3d Wannier functions at a single height of 0.5 nm, no chalcogen p orbitals (although the topmost Te/Se layer usually dominates STM tunneling), and four discrete gap ratios; the code is not given (Methods Topic 5). Within this model s± gives zeros or deep minima at other positions, not along md. The robustness of the zero lines across tips and setpoints (C-07) argues against accidental zeros, and C-010 reaches the same conclusion independently (abstract only). **What would resolve it:** s± calculations with DFT-derived Wannier functions including Te/Se p orbitals, over tip heights and gap ratios; or an on-line gJ profile showing a quadratic zero (Ic crossing linearly through zero) with a stated noise floor.

#### 3.2.2 The title and conclusion state as direct what is inferred (D-11, D-12)

What is imaged is gJ ∝ |Ic|², which the paper itself says cannot give the sign of Ic and describes as "partial phase-sensitivity" (SM p. 21; B-06; C-001). The sign reversal follows from the positions of the zeros through D-01 and from the exclusion of alternatives, one of which (D-06) is model-dependent. The SM itself notes that, unlike the SQUID experiment, the interference here cannot be tuned from destructive to constructive. "Precise microscopic evidence" (Conclusion, p. 11) is not backed by a quantitative measure of how close to zero the lines are (C-06, Methods Topic 7). The supported reading is: direct real-space imaging of Josephson zero lines located where a sign-reversing σd-odd state requires them. **What would resolve it:** wording matched to the evidence, or a measurement that reads the relative sign, such as interference against a reference channel of known phase (as in C-007).

## 4. Minor and cosmetic points

- C-04: the 2Q-versus-Q difference alone does not exclude a setpoint effect at the in-gap 5 mV setpoint; the 14 mV repeat and bias maps do, and should be cited for this point.
- C-09: the general rule that higher harmonics "should be much weaker" is not sound as stated; the conclusion stands on other data.
- D-08: the inference that spin-orbit coupling is smaller than the gap leans on an FeSe study (C-006, from ref. 51) that expects finite hybridization; the extension to Fe(Te,Se) is not shown.
- E-02: universality of nodeless d-wave across electron-doped monolayers rests on two films on SrTiO3; the earlier report of plain s-wave in FeSe/SrTiO3 from impurity studies (C-008, ref. 14) is not discussed.
- E-07: the claim that the technique distinguishes d from s at the atomic scale rests on small, unmatched fields across five systems.
- F-02: "first real-space interference evidence" should acknowledge the concurrent independent preprint [C-010]; the sign reversal is inferred (as in 3.2.2).
- Reproducibility reporting: number of films, fields and tips examined, and whether any field lacked the pattern, are not stated; "almost vanishes" and "very good agreement" are not quantified (Methods Topic 7).
- GN² scaling of gJ (B-02) is not shown although Fig. 1E–F contain the data; tip preparation is not described (Methods Topics 1, 3).
- No normalization of gJ by a normal-state conductance (Methods Topic 2).
- No data or code statement; the maps on which the zero-line claim rests cannot be re-analysed (Methods Topic 9).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

All 59 references matched their bibliographic records. Eight were read in depth (`04_references/`). The theory of the SJTM interference signal (ref. 44, C-001), the earlier SJTM work on FeTeSe and its uniform gJ (refs. 39, 37; C-002, C-005), the P4/nmm pairing classification (ref. 48, C-003) and the STM phase-interference precedent (ref. 32, C-007) support the uses made of them. Ref. 18 (C-004) supports the proposed nodeless d-wave state in part: it predicts it for monolayer FeSe, not Fe(Te,Se) specifically. Ref. 51 (C-006) supports D-08 only in part. Ref. 14 (C-008, abstract) reports plain s-wave in FeSe/SrTiO3, which the paper cites but does not reconcile with its conclusion. Ref. 32 has a publisher correction (figure axis typo) and ref. 48 an in-place correction record of 2019-01-07; neither bears on the uses here. Relevant work not cited: the concurrent independent preprint by Li et al. [C-010].

## 7. Methods

Sound: the Josephson regime is demonstrated (Topic 1); the signal is registered to the film lattice and atomic sites (Topic 4); controls on bulk Fe(Te,Se), Pb/Si(111) and BSCCO are well chosen (Topic 6); growth and characterization are adequate (Topic 8). Sound in substance, with small gaps: setpoint effects are excluded by one out-of-gap repeat and bias maps but no normalization is used (Topic 2); tip preparation is undescribed and junction symmetry assumed (Topic 3). Gaps: the s± model is crude and its code is unavailable (Topic 5); replication counts and uncertainties are not reported (Topic 7); data and code are not available (Topic 9).

## 8. What would settle the open questions

No Critical findings, so no minimal set is marked. Most decisive first:

1. A measurement sensitive to the sign of Ic, for example interference with a reference channel of known phase, or tuning the interference from destructive to constructive (D-11, D-12).
2. s± calculations with realistic Wannier functions including Te/Se p orbitals, over tip heights and gap ratios, with code (D-06, D-10).
3. Quantitative on-line and off-line gJ profiles across md lines with a stated noise floor, distinguishing a true zero from a minimum (C-06, D-12).
4. Counts of films, fields and tips examined and whether any lacked the pattern; maps at more than one out-of-gap setpoint or normalized by GN (C-07, Topics 2, 7).
5. Discussion of the plain s-wave impurity result of ref. 14 and of the concurrent preprint (E-02, F-02).
6. Deposition of the gJ maps and the model code (Topic 9).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: half-unit-cell periodic Josephson modulation | established |
| C-06: gJ almost vanishes along NNN Fe–Fe (md) lines | established |
| C-07: zero lines intrinsic, robust to setpoint and tip | established |
| D-01: pairing odd under σd | established |
| D-06: s± highly unlikely to give the zero lines | established in part |
| D-09: consistent with sign-reversal nodeless d-wave (abstract) | established |
| D-10: most compatible with nodeless d-wave (conclusion) | established |
| D-11: title, direct imaging of sign-reversal state | established in part |
| D-12: precise evidence for antiphase destructive interference | established in part |
| F-03: phase information at the sub-unit-cell scale | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 1-UC Fe(Te,Se)/STO grown by MBE | 1 | Supported | none | High |
| A-02 | Te content x ≈ 0.3 from layer thickness | 1 | Supported | none | Medium |
| A-03 | Only electron pockets (QPI) | 1 | Supported | none | Medium |
| A-04 | Full gap >10 meV; gap closes near 58 K | 1 | Supported | none | High |
| A-05 | Comparable full gaps at four site types | 1 | Supported | none | High |
| B-01 | Fluctuation-dominated Josephson signatures (Im, gJ) | 1 | Supported | none | High |
| B-02 | Im ∝ gJ ∝ Ic² | 1 | Supported | none | Medium |
| B-03 | Pb tip gap 0.92 meV | 1 | Supported | none | High |
| B-04 | Channel interference survives DCB regime | 2 | Supported | none | Medium |
| B-05 | σ-odd pairing forces Ic = 0 on invariant points | 2 | Supported | none | Medium |
| B-06 | gJ cannot give the sign of Ic | 1 | Supported | none | High |
| B-07 | Phase tests established d-wave in cuprates | 1 | Supported | none | High |
| B-08 | Phase tests in FeSCs hampered by multiband pairing | 1 | Supported | none | Medium |
| C-01 | gJ vanishes on atoms, peaks at Fe–Fe bond midpoints | 2 | Supported | none | High |
| C-02 | Half-unit-cell periodic Josephson modulation | 2 | Supported | none | High |
| C-03 | 2Q in gJ vs Q in topography | 2 | Supported | none | High |
| C-04 | Wavevector difference demonstrates no setup effect | 2 | Partially Supported | Minor | Medium |
| C-05 | Same 2Q at a different setpoint | 2 | Supported | none | Medium |
| C-06 | gJ almost vanishes along NNN Fe lines (md) | 2 | Supported | none | Medium |
| C-07 | Zero lines intrinsic (setpoints, tips) | 2 | Supported | none | Medium |
| C-08 | Not junction-conductance variation | 2 | Supported | none | Medium |
| C-09 | Higher harmonics "should be much weaker" | 1 | Partially Supported | Minor | Medium |
| C-10 | Minima ≈ 0 after g0 subtraction | 1 | Supported | none | Medium |
| C-11 | 0.14 nm ≪ ξ: not bulk-type inhomogeneity | 2 | Supported | none | Medium |
| C-12 | Superfluid density unlikely to modulate ~100% | 2 | Supported | none | Medium |
| D-01 | Pairing odd under σd | 3 | Supported | none | Medium |
| D-02 | Pairing even under σv | 2 | Supported | none | Medium |
| D-03 | Consistent with proposed nodeless d-wave | 2 | Supported | none | Medium |
| D-04 | Nodeless d-wave = B2g | 2 | Supported | none | High |
| D-05 | Plain s-wave highly unlikely | 2 | Supported | none | Medium |
| D-06 | s± highly unlikely to give zero lines | 3 | Partially Supported | Major | Medium |
| D-07 | Model Ic² in very good agreement | 2 | Supported | none | Medium |
| D-08 | No pocket mixing, so SOC below gap | 2 | Partially Supported | Minor | Medium |
| D-09 | Consistent with sign-reversal nodeless d-wave (abstract) | 3 | Supported | none | Medium |
| D-10 | Most compatible with nodeless d-wave (conclusion) | 3 | Supported | none | Medium |
| D-11 | Title: direct imaging of sign-reversal state | 3 | Partially Supported | Major | Medium |
| D-12 | Precise evidence for antiphase destructive interference | 3 | Partially Supported | Major | Medium |
| D-13 | Defect suppression consistent with sign reversal | 2 | Supported | none | Medium |
| E-01 | Zero lines in FeSe/STO | 2 | Supported | none | Medium |
| E-02 | Nodeless d-wave universal for e-doped monolayers | 3 | Partially Supported | Minor | Medium |
| E-03 | Bulk Fe(Te,Se) gJ relatively uniform | 1 | Supported | none | Medium |
| E-04 | Pb/Si(111) gJ uniform | 1 | Supported | none | High |
| E-05 | BSCCO: max over O, ≈0 on Cu diagonals | 2 | Supported | none | Medium |
| E-06 | BSCCO agrees with dx²−y² expectation | 1 | Supported | none | Medium |
| E-07 | Technique distinguishes d from s at atomic scale | 2 | Partially Supported | Minor | Medium |
| F-01 | Never reported in previous SJTM | 1 | Supported | none | Medium |
| F-02 | First real-space interference evidence for sign reversal | 2 | Partially Supported | Minor | Medium |
| F-03 | Sub-unit-cell phase information | 2 | Supported | none | Medium |
| F-04 | No fabrication needed; suits ultrathin films | 1 | Supported | none | High |
| F-05 | Starting point for SJTM interference experiments | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Choubey & Hirschfeld, Phys. Rev. B 110, 184519 (2024) (ref. 44) | full text (arXiv 2406.09878v1) | confirmed |
| C-002 | Wei et al., Chin. Phys. Lett. 42, 027404 (2025) (ref. 39) | full text (arXiv 2404.16683v2) | confirmed |
| C-003 | Eugenio & Vafek, Phys. Rev. B 98, 014503 (2018) (ref. 48) | full text (arXiv 1804.08056v2) | confirmed |
| C-004 | Agterberg et al., Phys. Rev. Lett. 119, 267001 (2017) (ref. 18) | full text (arXiv 1706.01978v3) | confirmed |
| C-005 | Cho et al., Nature 571, 541 (2019) (ref. 37) | full text (arXiv 1901.00149v1) | confirmed |
| C-006 | Zhang et al., Phys. Rev. Lett. 117, 117001 (2016) (ref. 51) | full text (arXiv 1512.06322v1) | confirmed |
| C-007 | Karan et al., Nat. Phys. 18, 893 (2022) (ref. 32) | full text (arXiv 2102.12521v2) | confirmed |
| C-008 | Fan et al., Nat. Phys. 11, 946 (2015) (ref. 14) | abstract | confirmed |
| C-009 | Naaman et al., Phys. Rev. Lett. 87, 097004 (2001) | abstract | confirmed |
| C-010 | Li et al., arXiv:2610.34382 (2026) | abstract | confirmed |
| C-011 | Yao et al., arXiv:2611.04815 (2026) | abstract | confirmed |
| C-012 | Tsuei & Kirtley, Physica C (2000), doi:10.1016/S0921-4534(00)01486-6 | abstract | confirmed |
| C-013 | Hirschfeld, Korshunov & Mazin, Rep. Prog. Phys. 74, 124508 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- Journal articles were read as their arXiv versions; differences from the published versions were not checked.
- C-008 to C-013 were read at abstract level only; statements resting on them are limited to what the abstracts say. The concurrent preprint C-010 in particular was not read in full.
- The content of the in-place correction to ref. 48 (record dated 2019-01-07) could not be seen.
- No raw data or code are available, so no map could be re-analysed (for example an on-line gJ profile) and the model calculations could not be rerun.
- References other than the eight read in depth were checked as bibliographic records only; ref. 30 was not checked for notices.
- The review was run by a single agent, without a separate fresh-context verification pass (see `07_verification.md`).
