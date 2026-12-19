# Review of "Sign changing pairing in single layer FeSe/SrTiO3 revealed by nonmagnetic impurity bound states"

| | |
|---|---|
| Paper | arXiv:2611.16679v1 (12 Nov 2026); published version Communications Physics 3, 75 (2020), doi:10.1038/s42005-020-0351-1 |
| Notices on the paper | none found (arXiv page and Communications Physics article page checked) |
| Review | standard; 2026-12-12 to 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplementary Information (Figs. S1-S19) was not available to this review: it is not in the arXiv PDF, there are no ancillary files, and the publisher's file host could not be reached from the review environment. Eleven claims whose evidence is only there are Cannot Evaluate.

## 1. Summary

The paper reports STM/STS on Fe-site "dumbbell" defects in single-layer FeSe/SrTiO3: sharp in-gap bound states whose hole-like part sits on the defect and electron-like part on four surrounding lobes, no resolvable field shift at 4.3 K up to 9 T, and a phase-referenced Fourier signal around one defect that changes sign between +4.4 and -4.4 meV. These observations are shown and hold (B-01, B-02, C-02, E-06). The conclusion that they give "unambiguous evidence" for sign-changing pairing and rule out plain s-wave does not follow (C-11, E-07, F-02, F-04, all Unsupported). The most important reason is that the defects' nonmagnetic character is not established (B-06): the 4.3 K data cannot resolve the expected Zeeman shift, the 400 mK data are only in the missing supplement, and the null result is not compared with the splitting that a nonmagnetic bound state should itself show. The other evidence does not discriminate either. Spatial electron-hole asymmetry also occurs for magnetic impurities in this very material (C-08). The DBS-QPI sign is not separated from the different real-space shapes of the bound state's particle and hole parts, nor compared with simulations (E-07).

**In plain language.** The authors found defects in a thin superconducting film that trap electrons at energies inside the superconducting gap. If those defects carry no magnetic moment, such trapped states would mean the superconducting wavefunction changes sign, an important clue to what drives superconductivity here. The paper shows the trapped states clearly. But its proof that the defects are non-magnetic, and its second test based on wave interference, both leave ordinary explanations open, so the claimed "unambiguous" conclusion is not yet established.

## 2. What the paper establishes

- **Sample and defects.** Single-layer FeSe films with a two-gap spectrum (A-01; gap magnitudes A-02 not checkable) and dense Fe-site-centred dumbbell defects created by Se capping and annealing (A-05, partly).
- **In-gap bound states.** Type A and B dumbbells host sharp in-gap resonances (B-01), with energies that vary from defect to defect between about -1.7 and -7.5 meV over 70 defects (D-03).
- **Field data at 4.3 K.** No shift or splitting larger than about 1 meV up to 9 T out-of-plane or 2 T in-plane (B-02). Applying both field orientations is the right test, and calibrating the low-temperature resolution against a Pb gap is the right approach (Topic 1).
- **Spatial particle/hole asymmetry.** For one type A defect, the -4.4 meV state is two-fold and on-site and the +4.4 meV state four-fold on lobes, confirmed by point spectra as well as maps (C-01, C-02). The states behave as Bogoliubov bound states (C-10, in part).
- **Doping correlation.** For three type A defects the bound-state energy and a normal-state peak near -0.25 eV move in tandem (D-02), with a hedged and appropriately limited interpretation (D-05); the wider correlation is shown on a subset without a statistic (D-04).
- **QPI and DBS-QPI data.** Conventional QPI reproduces the known ring pattern (E-01, E-02). Around one defect the phase-referenced, annulus-integrated signal has extrema of opposite sign at ±4.4 meV (E-05, E-06); the phase-referencing equations are correct (E-11). The Discussion's statement that s± and nodeless d cannot be distinguished by this method is properly limited (F-03).

## 3. Main problems

### 3.1 Critical

**(a) The pairing-symmetry conclusion rests on an unestablished nonmagnetic premise (C-11, F-02, F-04; through B-06).** The argument "in-plane nonmagnetic impurity + in-gap state ⇒ sign change" needs the defects to be nonmagnetic. The main-text field data are at 4.3 K (Fig. 1e-f), where thermal broadening (~1.3 meV) and 0.5 mV rms modulation exceed the ~0.5 meV shift a spin-polarised level would show at 9 T (B-03). The decisive 400 mK data are only in S6 (B-05, Cannot Evaluate). The paper states its 400 mK resolution suffices to resolve a 1 meV Zeeman splitting. Ref. 21 [C-003] sets out that in the sign-changing scenario a field "should split the resonance peak" of a nonmagnetic impurity, while in the sign-preserving one it shifts it. A null result is thus not the specific prediction of the paper's own scenario, and the paper does not discuss it (B-06, F-05). Further, an alternative mechanism for nonmagnetic in-gap states with sign-preserving gaps in FeSe systems with incipient bands [C-008] is not considered. *Would resolve it:* fitted 400 mK peak energies and widths versus field for several defects compared with both expected responses; a model calculation for FeSe/STO addressing the incipient-band mechanism.

**(b) The DBS-QPI "confirmation" does not separate a gap-sign effect from ordinary causes (E-07; also F-02, F-04).** g_pr(+E) is positive by construction (E-04), so the result is the negative integral at -4.4 meV. The ±4.4 meV maps have very different shapes (central blob vs four lobes at r0 ≈ 5 Å, Figs. 2b-c, 5b-c). That difference alone makes their Fourier components differ in sign near q ≈ 2.4/r0 ≈ 0.58π/aSe-Se, inside the integration annulus. The same particle/hole asymmetry occurs for magnetic impurities in sign-preserving superconductors (C-08; [C-002]). The method's originators reached their conclusion by q-resolved comparison with simulations, and show that magnetic impurities in s± also flip the sign [C-005]. Later work notes the need for sub-percent-unit-cell centring and the limits of the bound-state regime [C-009]. The paper gives no centring procedure, no field-of-view or drift details, no pocket assignment for the annulus ("inter- or intra-pocket"), and no simulation; the maps were stabilised at 12 mV, inside the energy range of the states [C-010]. *Would resolve it:* g_pr simulated for FeSe/STO with sign-preserving (magnetic impurity) and sign-changing gaps over the same window, plus the centring procedure and maps at a setpoint outside the gap.

### 3.2 Major

- **Electron-hole spatial asymmetry is not evidence of unconventional pairing (C-08).** Particle/hole spatial asymmetry is general to Bogoliubov bound states [C-001], and was observed for magnetic Cr adatoms on this same material by a study that concluded plain s-wave [C-002]; ref. 21 says the same [C-003].
- **The 400 mK field data are missing (B-05)** and the "unambiguous" nonmagnetic conclusion is Unsupported (B-06).
- **The abstract's "consistent with a sign-changing order parameter" (F-05)** holds only in the narrow sense that 4.3 K data do not conflict with it; the field data do not discriminate.
- **The DBS-QPI expectation is stated more generically than the cited method supports (E-03).**

## 4. Minor and cosmetic points

- Symmetry of the ±4.4 meV states is reversed in two sentences (C-03, C-04), contradicting Fig. 2 and the abstract.
- The integration window appears as 0.24π/a with a = Fe-Fe bond length, 0.24/aSe, and 0.24π/aSe-Se; these differ by √2 or π; ref. 26's window is copied without π (E-10).
- Tc = 60 K attributed to ref. 28, which reports a gap opening at ~50 K, between 50 and 60 K (A-03); ref. 28 lacks its article number (85); ref. 6's first author is printed "Qing-Yan, W."; refs. 24-25 lack the decimal point in their arXiv numbers.
- The Fe-vacancy assignment of type A conflicts with ref. 21, which assigns the in-gap-state dumbbell to Se_Fe; the DFT basis is in the missing S4 (A-06).
- The 4.3 K field data are presented as "indicating" nonmagnetic character although they cannot resolve the expected Zeeman scale (B-03).
- Fig. 3g shows ~11 of 70 defects with no correlation statistic (D-04); interpretation of the -0.26 eV peak shift as doping is untested (D-01); type B data in S10.
- Lobe orientation relative to the lattice is not shown in Fig. 2c (C-06).
- The paper summarises ref. 21 as finding bound states for K adatoms; the arXiv version of ref. 21 says it is "difficult to tell whether a new bound-state peak emerges" (ref_21).
- Ref. 31's formula gives ~0.54 meV at 9 T for S = 1/2, not the "~1 meV" quoted (B-07).
- Four-fold symmetrized FFTs only; unsymmetrized not shown (E-01).
- Cuprate impurity-state asymmetry described as a "proven phase sensitive method" and "unambiguous evidence" for d-wave (F-06).
- Uncited relevant theory: Gao et al., PRB 96, 220507 (2017) [C-008].

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Deep-dives: ref. 1 [C-001] supports in part (Anderson's theorem yes; e-h asymmetry as a sign test no). Ref. 13 [C-002] is described accurately and itself shows e-h asymmetry for magnetic adatoms. Ref. 21 [C-003] supports in part: it is more cautious than the paper's summary, assigns the defects differently, and predicts a field splitting for the sign-changing case. Refs. 24-25 [C-004, C-005] support in part: the equations are right, but the method's conclusions rely on q-resolved simulations not reproduced here. Ref. 26 [C-006] supports (window miscopied). Ref. 31 [C-007] supports in part (linear Zeeman shift yes; "~1 meV at 9 T" not confirmed). Ref. 28 [C-011] supports in part (~50 K, not 60 K). Not read: ref. 20 (review cited for the candidate symmetries), ref. 22 (no open copy found), refs. 2-4, 8, 32, 33, 35.

## 7. Methods

- Spectroscopy and field test (Topic 1): resolution calibration approach sound; 4.3 K data insufficient; 400 mK data missing; scenario predictions not compared.
- Maps and setpoint (Topic 2): 12 mV setpoint inside the relevant energy range; acquisition mode and tip checks not stated; point spectra independently confirm the asymmetry.
- Phase-referenced analysis (Topic 3): equations correct; centring, drift, pocket assignment and simulations absent; window units inconsistent.
- Samples (Topic 4): growth and anneal conditions well described; defect identity contested and its DFT basis unavailable.
- Statistics (Topic 5): 70-defect histogram is a strength; DBS-QPI on one defect in the main text.
- Availability (Topic 6): data on request; supplement not posted with the preprint.
- Consistency (Topic 7): several internal inconsistencies, all minor.

## 8. What would settle the open questions

1. **(Critical (a))** 400 mK bound-state energies and widths versus field (both signs, in- and out-of-plane) for several type A and B defects, fitted with uncertainties and compared with the linear shift expected for a magnetic scatterer and the splitting expected for a nonmagnetic one.
2. **(Critical (b))** DBS-QPI simulations for the FeSe/STO band structure with a realistic Fe-site impurity, sign-preserving (with magnetic scattering) versus s± and nodeless d, integrated over the same window and compared with Fig. 5i.
3. **(Critical (b))** The centring procedure and its precision, field of view, pixel size and drift correction for Fig. 5; repetition with maps stabilised outside the gap.
4. **(Critical (a))** A model estimate for in-gap states of nonmagnetic Fe-site defects with a sign-preserving gap and the incipient Γ band [C-008].
5. Posting of the Supplementary Information (S1-S19) and raw maps.
6. DBS-QPI on all isolated defects in a field of view, with the distribution of results.
7. Text corrections (C-03, C-04, E-10, A-03, references 6, 24, 25, 28).

Items 1-3 are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: no shift or splitting of the bound states up to 9 T (4.3 K) | established |
| C-02: hole state two-fold, electron state four-fold | established |
| E-06: positive and negative peaks at ±4.4 meV in integrated DBS-QPI | established |
| F-05: field independence "consistent with a sign-changing order parameter" | established in part |
| C-11: in-gap states with e-h asymmetry give unambiguous evidence for sign change | not established |
| E-07: DBS-QPI indicates a sign-changing pairing parameter | not established |
| F-02: plain s-wave ruled out | not established |
| F-04: unambiguous evidence for sign-changing pairing | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film morphology, grain boundaries | 1 | Supported | none | High |
| A-02 | Δ1 = 11.1, Δ2 = 17.5 meV | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Tc = 60 K from own ARPES [28] | 1 | Partially Supported | Minor | High |
| A-04 | Defect density 5.0×10^11 → 1.5×10^13 cm^-2 | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Types A, B are 90%, Fe-site dumbbells | 1 | Partially Supported | Minor | Medium |
| A-06 | Type A is the Fe vacancy | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | Bound states at -2.7 and -8.3 meV | 1 | Supported | none | Medium |
| B-02 | No shift or splitting to 9 T / 2 T (4.3 K) | 2 | Supported | none | Medium |
| B-03 | 4.3 K data indicate nonmagnetic | 2 | Unsupported | Minor | High |
| B-04 | 0.36 meV resolution at 400 mK | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | No shift at ±9 T at 400 mK (S6) | 2 | Cannot Evaluate | Major | Medium |
| B-06 | Defects "unambiguously" nonmagnetic | 3 | Unsupported | Major | Medium |
| B-07 | KFe2Se2 Zeeman shift ~1 meV at 9 T | 1 | Partially Supported | Minor | Medium |
| C-01 | States confined, e and h differ | 1 | Supported | none | High |
| C-02 | Hole two-fold, electron four-fold | 2 | Supported | none | Medium |
| C-03 | "+4.4 C2, -4.4 C4" | 1 | Contradicted | Cosmetic | High |
| C-04 | "two-fold electron, four-fold hole" | 1 | Contradicted | Cosmetic | High |
| C-05 | Site-by-site evolution (S7) | 1 | Cannot Evaluate | Minor | Medium |
| C-06 | Lobes along Fe-Fe, in Fe plane | 2 | Partially Supported | Minor | Low |
| C-07 | Type B similar (S8) | 1 | Cannot Evaluate | Minor | Medium |
| C-08 | Cuprate-like asymmetry indicates unconventional pairing | 3 | Unsupported | Major | High |
| C-09 | 77 K normal-state control (S9) | 2 | Cannot Evaluate | Minor | Medium |
| C-10 | Defining signatures of Bogoliubov quasiparticles | 2 | Partially Supported | Minor | Medium |
| C-11 | Unambiguous evidence for sign change (intro) | 3 | Unsupported | Critical | Medium |
| D-01 | -0.26 eV peak shift indicates local doping | 2 | Partially Supported | Minor | Medium |
| D-02 | Tandem shift for defects I-III | 1 | Supported | none | High |
| D-03 | Range -1.7 to -7.5 meV over 70 defects | 1 | Supported | none | Medium |
| D-04 | Normal-state vs bound-state correlation | 2 | Partially Supported | Minor | Medium |
| D-05 | Electron doping a possible cause | 2 | Supported | none | Medium |
| E-01 | Nine-ring QPI | 1 | Supported | none | Medium |
| E-02 | q1 intra-, q2/q3 inter-pocket | 1 | Supported | none | Medium |
| E-03 | DBS-QPI expectation of ± peak pair | 2 | Partially Supported | Major | Medium |
| E-04 | g_pr(+E) positive everywhere | 1 | Supported | none | High |
| E-05 | Annulus overwhelmingly negative at -4.4 meV | 2 | Supported | none | Medium |
| E-06 | ± peaks at ±4.4 meV in Fig. 5i | 2 | Supported | none | High |
| E-07 | DBS-QPI indicates sign change | 3 | Unsupported | Critical | Medium |
| E-08 | Robust to integration window (S15) | 1 | Cannot Evaluate | Minor | Medium |
| E-09 | Other defects agree (S16, S17) | 2 | Cannot Evaluate | Minor | Medium |
| E-10 | Integration window and units | 1 | Contradicted | Minor | High |
| E-11 | cos(π) = −1 phase term | 1 | Supported | none | High |
| F-01 | Three candidate symmetries [20] | 1 | Cannot Evaluate | Minor | Low |
| F-02 | Plain s-wave ruled out | 3 | Unsupported | Critical | Medium |
| F-03 | s± and d not distinguishable here | 1 | Supported | none | Medium |
| F-04 | Unambiguous evidence (abstract) | 3 | Unsupported | Critical | Medium |
| F-05 | Field independence consistent with sign change | 2 | Partially Supported | Major | Medium |
| F-06 | Cuprate asymmetry unambiguous d-wave evidence | 2 | Partially Supported | Minor | Low |

Totals: 15 Supported, 10 Partially Supported, 7 Unsupported, 3 Contradicted, 11 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Balatsky, Vekhter, Zhu, Rev. Mod. Phys. 78, 373 (2006) [ref. 1] | full_text | confirmed |
| C-002 | Fan et al., Nat. Phys. 11, 946 (2015) [ref. 13] | full_text | confirmed |
| C-003 | Liu et al., Phys. Rev. B 97, 024502 (2018) [ref. 21] | full_text | confirmed |
| C-004 | Chi et al., arXiv:1710.09089 (2017) [ref. 24] | full_text | confirmed |
| C-005 | Chi et al., arXiv:1710.09088 (2017) [ref. 25] | full_text | confirmed |
| C-006 | Gu et al., Phys. Rev. B 98, 134503 (2018) [ref. 26] | full_text | confirmed |
| C-007 | Li et al., Nat. Phys. 8, 126 (2012) [ref. 31] | full_text | confirmed |
| C-008 | Gao et al., Phys. Rev. B 96, 220507 (2017) (not cited by the paper) | full_text | confirmed |
| C-009 | Sharma et al., npj Quantum Mater. 6, 7 (2021) (later work) | full_text | corrected |
| C-010 | Macdonald et al., Nanotechnology 27, 414004 (2016) (checklist benchmark) | full_text | confirmed |
| C-011 | Yang et al., Nat. Commun. 10, 85 (2019) [ref. 28] | full_text | confirmed |
| C-012 | Zhang et al., Commun. Phys. 3, 75 (2020) (published version of the paper) | full_text | confirmed |
| C-013 | Erratum record on Hirschfeld, C. R. Phys. 17, 197 [ref. 5] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Information (S1-S19) not available: the arXiv posting has none and the publisher's file host (static-content.springer.com) was refused by the review environment's network proxy. Eleven claims are Cannot Evaluate for this reason, including the 400 mK field data (B-05) that bear directly on the main conclusion.
- Not read: ref. 20 (cited for the candidate symmetries, F-01), ref. 22 (no open copy located), refs. 2-4, 8, 32, 33, 35. The ref. 5 erratum was seen only as a record (C-013), and is not used for any claim.
- References were read in their arXiv versions; published versions may differ in wording (relevant to the ref. 21 summary).
- The form-factor estimate in E-07 is a reviewer's order-of-magnitude argument from the figure, not a calculation of the paper's data; no raw data were available to test it.
- Run in a single agent (no sub-agent tool in this session); Phase 7 was therefore not done in a fresh context.
