# Review of "Direct real-space imaging of sign-reversal superconducting state by scanning Josephson tunneling"

| | |
|---|---|
| Paper | arXiv:2610.38421, v1 (28 Oct 2026) |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-19); no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses a scanning tunneling microscope with a Pb-coated (s-wave) tip at 50-150 mK to map the zero-bias Josephson conductance gJ ∝ Ic² on monolayer Fe(Te,Se)/SrTiO3. It reports that gJ is modulated with half the Te/Se lattice period (about 0.19 nm), is near zero on atoms and along the diagonal mirror lines through them, and is largest at the midpoints of nearest-neighbour Fe-Fe bonds; a symmetry argument turns this into the statement that the pairing function is odd under the diagonal mirror reflection, which, with the fully gapped spectrum, is read as consistent with a nodeless d-wave state, and the same pattern is seen on monolayer FeSe/SrTiO3 and on Bi2Sr2CaCu2O8+x but not on bulk Fe(Te,Se) or Pb/Si(111). The review finds the observation, its reproducibility across two setpoints and two tips, the exclusion of the obvious set-up artefacts, and the symmetry inference (under its stated assumptions) well supported (37 of 46 claims Supported). What does not stand as written is the wording of the title and of the closing statement of the conclusion: the images show |Ic|², a magnitude, so the sign reversal is inferred from symmetry and not imaged (I-1, Major). Two smaller overreaches are Minor: the statement that nodeless d-wave pairing is "a universal pairing symmetry" of heavily electron-doped monolayer Fe-based superconductors rests on two films on one substrate and does not engage the STM study that reports plain s-wave pairing in FeSe/SrTiO3 (E-02), and the different wavevectors exclude a height-driven modulation but not every set-up effect (C-02). The single most important reason is the one the paper's own supplement states: SJTM here gives only partial, symmetry-based phase sensitivity.

**In plain language.** The authors scanned an atom-sharp superconducting tip across a one-atom-thick iron-based superconductor and measured how easily electron pairs hop between tip and film. The hopping signal switches off along certain lines through the atoms, as it would if the superconducting state changes sign across those lines, and does not do so in ordinary reference superconductors. The pattern is convincing and shows up with different tips and settings. But the measurement shows where the signal is zero, not the sign itself, so the title's "Direct real-space imaging of sign-reversal" is stronger than what was measured, and the broader claim that all similar materials behave this way is not shown.

## 2. What the paper establishes

- **A real, reproducible, symmetry-structured signal (B-01, B-02, B-03, B-04, B-05, B-06, B-07).** On 1-UC Fe(Te,Se)/STO the zero-bias Josephson peak is about 1.4 µS at bond midpoints and ≲ 0.1 µS elsewhere along the cut of Fig. 2D (gJ ratio ≲ 8 %, Ic ratio ≲ 0.28; ≲ 0.2 after a constant background subtraction); the 2Q Fourier peak is about 4.5 times the Q peak; a continuous network of near-zero gJ lies on both diagonal mirror lines in three maps (Fig. 3B, S6B, S7B), with two setpoints (5 mV/2-6 nA; 14 mV/80 nA) and two tips. A residual of about 8 % in gJ is what pixel sampling alone would leave at a half-pixel offset from the line (calculation in B-05).
- **Not a junction-conductance or height artefact (C-01, C-03, C-04; C-02 in a narrower form).** At the 14 mV setpoint, the conductance spectra at four site types overlap within ≈ 15 % while gJ differs by more than a factor of 10 (fig. S4); a single-harmonic height effect would give a 2Q/Q amplitude ratio below 1 (0.17-0.43 for x = 0.7-2, computed from the modified Bessel functions; this excludes a height-driven modulation, not every set-up effect, C-02), against about 4.5 observed; the pattern is absent from conductance maps at |V| ≥ 0.2 mV.
- **A sound symmetry argument within its assumptions (D-01, D-02, D-03, D-04, D-05, D-06, D-11).** For a point-like s-wave tip and lowest-order tunneling, Ic(r) transforms like the sample's pair function, so a continuous zero line on a mirror plane requires an order parameter odd under that mirror, while A1g states (plain s, extended s±) are not forced to vanish there. With the full gap, the data are consistent with a nodeless d-wave (B2g) state. The paper states the limit of its method (|Ic|² only, "partial phase-sensitivity", SM pp. 21-22).
- **Controls (E-01, E-03, E-04, E-05).** Bulk Fe(Te,Se) and Pb/Si(111) show no half-period modulation; FeSe/STO and Bi2212 show the zero-line pattern, in agreement with the published prediction for the cuprate (C-001). The model maps (D-08) reproduce the pattern, but that agreement is largely fixed by symmetry.
- **Routine parts (A-01, A-02, A-04 to A-09, C-05, D-09, D-10, F-02, F-04, F-07).** Film preparation, gap and gap-closing temperature, the Josephson hallmarks and Ic² scaling [C-008, C-011], the coherence length [C-009], the principle of interference in the DCB regime [C-002], and hedged statements of significance.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Title and conclusion describe a sign measurement that the data do not make (F-01, F-06)

What is imaged is gJ ∝ |Ic|², a magnitude. The supplement says so: gJ "only reflects the magnitude of Ic" and the "'phase-sensitivity' in SJTM experiments does not imply the ability to determine the sign of the Josephson critical current Ic" (SM p. 21), and the sensitivity is "partial" because the interference is always destructive and cannot be tuned to constructive as in the dc SQUID experiment (SM p. 22; D-11). The sign reversal is therefore inferred, through the lowest-order point-like-tip theory [C-001] and a symmetry argument (D-01, D-02), and the contributions of the two "antiphase condensates" are separated only in the model (fig. S14D, E), not observed. In the one SJTM experiment opened here that detects a sign change of Ic directly, a second channel serves as a reference [C-002]; nothing of the kind is present here. Against that, the title says "Direct real-space imaging of sign-reversal superconducting state" (F-01) and the conclusion says "precise microscopic evidence for the destructive quantum interference from antiphase superconducting condensates directly in real space" (F-06). The strongest reading that the evidence supports is: real-space imaging of a Josephson signal whose symmetry-enforced zero lines show that the order parameter is odd under the diagonal mirror reflection, which implies a sign change between the mirror-related pockets within the stated assumptions. The wording in the main text of the abstract ("consistent with"; D-06) and the SM already comes close to that; the title and the conclusion do not, and the main text (pp. 1-11) never states that gJ gives only the magnitude of Ic: that limit is in the SM only (pp. 21-22). The authors' best reply is that the SM defines "phase-sensitivity" as outcomes "determined by the phase structure of the superconducting order parameter", that the interference is the key evidence for the d-wave symmetry in the same way as in the SQUID work (SM p. 22), and that the abstract says "consistent with"; this answers the abstract sentence "sub-unit-cell scale superconducting phase information" (F-03, Supported in that sense) but not the unhedged title ("Direct ... imaging of sign-reversal") or the conclusion ("precise microscopic evidence ... directly in real space"), which go on to ignore the limit the SM states, so both stay Major. **What would resolve it:** rewording to symmetry-based inference, or a measurement in which the relative phase between two channels is tuned.

There is no second Major finding. The universality statement (E-02) was rated Major in the first draft and is Minor after the defence pass (section 4).

## 4. Minor and cosmetic points

- E-02 (p. 10): "a universal pairing symmetry for the heavily electron-doped monolayer Fe-based superconductors" rests on one FeSe/STO map and line cut added to Fe(Te,Se)/STO with x ≈ 0.3, on one substrate, with no count of films or tips; the supported statement is that the pattern does not depend on the Te content between those two compositions. The sentence is hedged ("suggesting"), occurs once, and the Conclusion (p. 11) restricts the d-wave identification to Fe(Te,Se)/STO, so no other conclusion needs it. The paper cites, inside a block of ten references, a STM study that concludes plain s-wave pairing for FeSe/SrTiO3 from impurity responses [C-003] and one that concludes d-wave from step edges [C-012], and discusses neither; an account of how the zero lines and the impurity results of [C-003] fit together is missing.
- C-02 (p. 6): different wavevectors in gJ and topography exclude a single-harmonic height effect (computed 2Q/Q ratio 0.17-0.43 against about 4.5 observed) but not every set-up effect, as "demonstrate" says; a gJ(GN) approach curve at a zero-line position and at a midpoint would settle it.
- F-03: the abstract sentence "sub-unit-cell scale superconducting phase information" is Supported in the sense the SM defines (SM p. 21: outcomes determined by the phase structure of the order parameter); a phrase in the abstract saying that the sensitivity is partial and symmetry-based would prevent the reading as a phase measurement.
- A-03: the main text says the electron-only Fermi surface is "confirmed" by QPI; the SM says the absence of q4 scattering "suggests" it.
- C-06 (S16): suppression of gJ near one unidentified defect does not discriminate between sign-changing pairing and an s-wave state with a magnetic pair-breaker, or a height change.
- D-07: [51] does not state that no pocket mixing was observed and expects finite hybridisation (C-004); a bound on the SOC (≈ 3 meV in the k·p model of C-006, a calculation) supports the inequality used.
- E-06, F-05: the controls are single maps and line cuts without counts; "robust and reliable" and "distinguish between d-wave pairing and s-wave pairing at the atomic scale" are broader than the distinction of mirror parity shown.
- No uncertainty is given on gJ, on x ≈ 0.3, or on Tc (a five-point linear extrapolation to 58 K, S2C); no count of films, tips or areas; no contrast statistics for the zero lines.
- The normal-state conductance at the 5 mV setpoint of Figs. 1-3 is not shown, and gJ is not normalised to GN (C-008 uses (Ic RN)²); the 14 mV data cover this (C-01). An approach curve gJ(GN) at a zero-line position and at a midpoint would close it.
- Model: Zeff = 3.7 is attributed to Fe-3d; Slater's rules (a calculation) give 6.25 for 3d and 3.75 for 4s (the Clementi-Raimondi table, C-015, was not read); the tight-binding model [C-007] is qualitative; the agreement between model and data is fixed by symmetry (D-08).
- The symmetry classification [C-005] assumes the glide-mirror symmetry that the same group reports to be broken in these films [C-009]; this does not affect the σd-even/odd separation.
- Background subtraction differs between datasets (constant g0 for Fig. 2; g(±140 µV) for Bi2212; none stated for the maps), and the Pb/Si(111) map scale (65-96 nS) does not include the line-cut values (≈ 52 nS).
- Fig. 5H (Bi2212): 1 nm field of view (≈ 2.6 unit cells) and a minimum of 6 nS, not zero.
- Ref. 60 [C-010] reports the c-axis Pb/YBCO Josephson current as evidence of an s-wave admixture, not of inhomogeneity as the SM's "might originate" suggests.
- A relevant earlier SJTM study of Bi2Sr2CaCu2O8+x with a conventional tip (Kimura et al., PRL 101, 037002 (2008)) is not cited (C-014, unverified).
- SM p. 22 also says the work offers "for the first time" the sub-unit-cell resolution to detect d-wave superconductivity; the priority statements were not independently checked.
- Cosmetic: "below 150 mK" (pp. 3, 17) against T = 151 mK in the caption of fig. S5.

## 5. Concerns raised at intake

Not applicable: this was a standard review and no concerns were given.

## 6. References

Reads of 13 sources (C-001 to C-013) support the paper's use of them, with these exceptions. [51] (C-004): supports only in part; its text expects finite hybridisation and does not report non-observation (D-07). [14] (C-003): reports plain s-wave pairing for FeSe/SrTiO3, the opposite of the paper's E-01/E-02 conclusion, and is cited only in a block (E-02). [60] (C-010): supports in part. [55] (C-007): a qualitative, rescaled model. [48] (C-005) was read at abstract level. All other references (for example 1-6, 23-30, 34, 40-47, 49, 50, 52-54, 56-59, 61) were not opened; record checks (arXiv or Crossref records) found matching records for 34 references (for 15 of them the preprint year differs from the journal year printed in the paper); three sources remain unverified (C-014, C-015, C-016: record only or not reached).

## 7. Methods

Sound: recipe and step height for the main film; raw spectra and I-V curves shown; the Josephson regime and Ic² scaling are standard; the tip gap is measured; the controls and second tip support the pattern; the symmetry argument and its limits are clearly written. Gaps: no normalisation to GN or approach curve at the 5 mV setpoint; no counts, uncertainties or contrast statistics; inconsistent background treatment between datasets; classification for a free-standing plane; model comparison by eye with limited discriminating power; no data or code deposition. Details in `05_methods.md`.

## 8. What would settle the open questions

1. gJ against GN (approach curves) at a zero-line position and at a midpoint on the same tip, at the 5 mV setpoint (closes C-01 and C-02 at that setpoint).
2. Counts of films, tips and areas, with the zero-line/maximum ratio and its uncertainty (B-05, B-06, E-06).
3. A measurement with a tunable relative phase or a reference channel, as in [C-002], or a rewording of the title and conclusion (I-1).
4. More compositions and substrates, and impurity experiments as in [C-003], with an account of the conflict with that study (E-02).
5. A quantitative comparison of the model with the data over height and orbital radius, and a wider s± scan (D-05, D-08).
6. Statements on the tip recipe, the glide-mirror point, and the background treatment; deposition of data and analysis code.

No Critical finding was made, so no smallest set for Critical findings applies.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: half-unit-cell (aTe/Se/2) periodic modulation of gJ | established |
| B-05: Josephson tunneling almost vanishes along the diagonal lines connecting next-nearest-neighbour Fe atoms | established |
| B-06: the zero lines are intrinsic (second setpoint, second tip) | established |
| D-02: the order parameter is odd under the diagonal mirror reflection | established (under the stated tip and junction assumptions) |
| D-05: plain s-wave and extended s± are highly unlikely | established |
| D-06: consistent with sign-reversal nodeless d-wave pairing | established (as hedged: consistent with, not an identification) |
| D-08: model reproduces the zero lines | established (adds little beyond symmetry) |
| F-01: "Direct real-space imaging of sign-reversal superconducting state" | established in part |
| F-02: "first microscopic real-space interference evidence for the sign-reversal" | established (priority not checked) |
| F-03: "sub-unit-cell scale superconducting phase information" | established, in the sense the SM defines (partial, symmetry-based) |
| F-06: "precise microscopic evidence for the destructive quantum interference from antiphase superconducting condensates" | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film growth | 1 | Supported | none | Medium |
| A-02 | Te content x ≈ 0.3 from the layer thickness | 1 | Supported | none | Medium |
| A-03 | Only electron pockets, "confirmed" by QPI | 2 | Partially Supported | Minor | Medium |
| A-04 | Full gap above 10 meV, Tc ≈ 58 K | 1 | Supported | none | Medium |
| A-05 | Josephson hallmarks in the approach series | 1 | Supported | none | High |
| A-06 | Im and gJ proportional to Ic squared | 1 | Supported | none | High |
| A-07 | Coherence length 1.7 nm | 1 | Supported | none | High |
| A-08 | Phase-sensitive Josephson experiments in cuprates | 1 | Supported | none | Medium |
| A-09 | Phase-sensitive tests in iron-based superconductors face setbacks | 1 | Supported | none | Medium |
| B-01 | gJ vanishes on atoms, large at bond midpoints | 2 | Supported | none | High |
| B-02 | Half-unit-cell periodic modulation | 2 | Supported | none | High |
| B-03 | Period aFe along x | 1 | Supported | none | High |
| B-04 | Dominant 2Q wavevectors, not Q | 2 | Supported | none | Medium |
| B-05 | Josephson tunneling almost vanishes along the diagonal lines | 2 | Supported | none | Medium |
| B-06 | Zero lines are intrinsic to the superconducting state | 2 | Supported | none | Medium |
| B-07 | Minima extremely close to zero after background subtraction | 1 | Supported | none | Medium |
| C-01 | Not a change in the normal-state tunneling conductance | 2 | Supported | none | Medium |
| C-02 | Different wavevectors show that a set-up effect is not responsible | 2 | Partially Supported | Minor | Medium |
| C-03 | Only near-zero-bias conductance maps show the modulation | 1 | Supported | none | Medium |
| C-04 | Not a higher harmonic of the lattice | 1 | Supported | none | Medium |
| C-05 | Superfluid-density modulation of this size and period is unlikely | 2 | Supported | none | Medium |
| C-06 | Suppression near a defect | 1 | Partially Supported | Minor | Medium |
| D-01 | Ic inherits the symmetry of the sample's anomalous function | 2 | Supported | none | Medium |
| D-02 | Zero lines imply a σd-odd order parameter | 3 | Supported | none | Medium |
| D-03 | Maxima at bond midpoints imply σv-even pairing | 2 | Supported | none | Medium |
| D-04 | Only A1g and B2g are nodeless spin-singlet states near M | 2 | Supported | none | Medium |
| D-05 | Plain s-wave and extended s± are highly unlikely | 3 | Supported | none | Medium |
| D-06 | Consistent with sign-reversal nodeless d-wave pairing | 3 | Supported | none | Medium |
| D-07 | No pocket mixing observed, so interband SOC is smaller than the gap | 2 | Partially Supported | Minor | Medium |
| D-08 | Model calculation agrees with the measured map | 2 | Supported | none | Medium |
| D-09 | Interference between channels can survive in the DCB regime | 2 | Supported | none | Medium |
| D-10 | Stable relative phase between channels suffices | 2 | Supported | none | Medium |
| D-11 | Partial phase sensitivity | 2 | Supported | none | High |
| E-01 | Monolayer FeSe/STO shows the same pattern | 2 | Supported | none | Medium |
| E-02 | Nodeless d-wave is "a universal pairing symmetry" of heavily electron-doped monolayer FeSCs | 3 | Partially Supported | Minor | Medium |
| E-03 | Bulk Fe(Te,Se) is uniform at the atomic scale | 1 | Supported | none | Medium |
| E-04 | Pb/Si(111) is uniform | 1 | Supported | none | Medium |
| E-05 | Bi2Sr2CaCu2O8+x shows maxima over O and zeros over diagonal Cu-Cu lines | 2 | Supported | none | Medium |
| E-06 | The controls "demonstrate" a robust and reliable technique | 2 | Partially Supported | Minor | Medium |
| F-01 | "Direct real-space imaging of sign-reversal superconducting state" | 3 | Partially Supported | Major | High |
| F-02 | "the first microscopic real-space interference evidence for the sign-reversal" | 3 | Supported | none | Medium |
| F-03 | "sub-unit-cell scale superconducting phase information" | 3 | Supported | none | Medium |
| F-04 | Not reported in previous SJTM experiments | 1 | Supported | none | Medium |
| F-05 | The technique distinguishes d-wave from s-wave at the atomic scale and is generally useful | 2 | Partially Supported | Minor | Medium |
| F-06 | "precise microscopic evidence for the destructive quantum interference from antiphase superconducting condensates" | 3 | Partially Supported | Major | Medium |
| F-07 | "could be the first visualization of the d-wave superconductivity at the atomic scale" | 2 | Supported | none | Medium |

## Appendix B: Sources

All sources were opened in this run at the access shown, except where marked. Statuses follow the rubric; the full list with quotations is in `citations.json`.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Choubey, P. J. Hirschfeld, Phys. Rev. B 110, 184519 (2024), arXiv:2406.09878 | full_text | confirmed |
| C-002 | S. Karan et al., Nat. Phys. 18, 893 (2022), arXiv:2102.12521 | full_text | confirmed |
| C-003 | Q. Fan et al., Nat. Phys. 11, 946 (2015), arXiv:1504.02185 | full_text | confirmed |
| C-004 | Y. Zhang et al., Phys. Rev. Lett. 117, 117001 (2016), arXiv:1512.06322 | full_text | confirmed |
| C-005 | P. M. Eugenio, O. Vafek, Phys. Rev. B 98, 014503 (2018), arXiv:1804.08056 | abstract | confirmed |
| C-006 | D. F. Agterberg et al., Phys. Rev. Lett. 119, 267001 (2017), arXiv:1706.01978 | full_text | confirmed |
| C-007 | D. Huang et al., Phys. Rev. B 93, 125129 (2016), arXiv:1509.07110 | full_text | confirmed |
| C-008 | D. Cho et al., Nature 571, 541 (2019), arXiv:1901.00149 | full_text | confirmed |
| C-009 | T. Wei et al., Chin. Phys. Lett. 42, 027404 (2025), arXiv:2404.16683 | full_text | confirmed |
| C-010 | K. A. Kouznetsov et al., Phys. Rev. Lett. 79, 3050 (1997), arXiv:cond-mat/9705283 | abstract | confirmed |
| C-011 | B. Jäck et al., Phys. Rev. B 93, 020504 (2016), arXiv:1511.08067 | full_text | confirmed |
| C-012 | Z. Ge et al., Nano Lett. 19, 2497 (2019), arXiv:1903.07670 | abstract | confirmed |
| C-013 | X. Liu et al., Science 372, 1447 (2021), arXiv:2007.15228 | full_text | confirmed |
| C-014 | H. Kimura et al., Phys. Rev. Lett. 101, 037002 (2008) (not cited by the paper) | metadata | unverified |
| C-015 | E. Clementi, D. L. Raimondi, J. Chem. Phys. 38, 2686 (1963) | metadata | unverified |
| C-016 | F. Li et al., Phys. Rev. B 91, 220503 (2015) | metadata | unverified |

### Citation verification

partial: the 13 sources on which statements of the review rest were opened (C-005, C-010 and C-012 at abstract level) and are confirmed; C-014 (a relevant uncited work, known from the reference lists of C-001 and C-013; its Crossref record was confirmed in Phase 7), C-015 and C-016 (records only) are unverified, and the statements that rest on them (the uncited prior study, the Zeff attribution, the composition calibration) are marked as such in the text. No Critical severity or Contradicted verdict rests on an unverified source.

## Appendix C: Limits of this review

- Of the paper's 61 references, only 10, 14, 18, 31, 32, 37, 38, 39, 44, 48 (abstract level), 51, 55 and 60 (abstract level) were opened (C-001 to C-013); all others, including the primary sources for the phase-sensitive cuprate experiments (refs. 1-4) and refs. 26-30, 34 and 56, were not opened, and refs. 34 and 56 are known only from their records (C-016, C-015).
- The review used the PDF of arXiv v1 with the supplement bound in; no raw data, code or ancillary files exist, so no value could be re-derived beyond what the figures show. Values read from figures carry the reading uncertainty stated where they are used (pages rendered at 90-300 dpi).
- The theory of Ref. 44 was read for the single-band cuprate; the multiband extension in SM pp. 20-21 was checked for internal consistency only, and the model calculation was not rerun.
- The priority statements ("first", "never reported") were checked against the cited SJTM studies that were opened; the others were not.
- Phase 7 was done by a separate agent (see `07_verification.md`); it lowered E-02 from Major to Minor, raised F-03 from Partially Supported (Major) to Supported, and lowered C-02 from Supported to Partially Supported (Minor).
