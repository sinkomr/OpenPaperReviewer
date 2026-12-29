# Review of "Direct Evidence of Unconventional Superconductivity in Doped Kagome system RV3Sb5"

| | |
|---|---|
| Paper | arXiv:2608.28848v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM spectroscopy of Sn-doped RbV3Sb5 (x = 0.3) at 270 mK: a full gap with a main scale of 0.68 mV and a weaker one near 0.18 mV, and defect-bound states with strongly unequal weight at positive and negative bias. These observations stand. The inference from them to chiral d+id pairing is conditional. It needs the defects to carry no magnetic moment. The paper argues this mainly from the absence of a Kondo line shape, with supporting points (no local spins in the host, no states at lower doping) that do not test these defects. A conventional s-wave state with a defect that has both potential and exchange scattering also gives an asymmetric state between the gaps. The paper argues in words (p. 10) that strong asymmetry then needs special tuning, but computes only pure cases, and its own pure-magnetic s++ and s± calculations already place (symmetric) states between the gaps (SI Fig. 11d,e). The data are compatible with chiral pairing; they do not yet show it.

**In plain language.** The researchers looked at how electrons behave around tiny defects in a superconductor. They saw clear lopsided signals there. Such signals could point to an unusual kind of superconductivity, but an ordinary kind with slightly magnetic defects could produce them too, and that possibility was not ruled out.

## 2. What the paper establishes

- Charge-density-wave order is absent in the x = 0.3 surface data and present at x = 0.06 (A-02). Sn sits mainly in the kagome plane (A-01).
- A full gap at x = 0.3 (B-02), coherence peaks at ±420 µeV at x = 0.06 (B-01), and a second, weaker energy scale near 0.2 mV (B-03).
- In-gap defect states, seen only inside the gap (C-03), with twofold oscillating patterns for one type (C-02), a localized single state between the gaps for another (C-05, C-07), type-I energies (C-01), and particle-hole asymmetry at all five defects shown (C-08). The defect position below the surface is stated with its limitation (C-11).
- Type-II spectrum: the calculation matches the measured peak within its width (E-06). The Knight-shift statement is as its source reports (F-06).
- Within the nonmagnetic model: no s++ states (E-01), symmetric s± states below the small gap (E-02), one-sided d+id weight for intraband scattering (E-03).
- Normal-state spectra are featureless, so a normal-state DOS asymmetry is unlikely to cause the effect (E-11). The pressure µSR analogy is reported as in the source (F-08).

The temperature and field series, the outside-gap map, the Pb calibration and the display of raw spectra beside subtracted ones are useful controls.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Magnetic-plus-potential scattering is not excluded (D-01, E-07, E-08, E-10, F-01)

The paper calls the defects nonmagnetic because there is no Kondo resonance above Tc (Figs. 2h, 5h). A weakly coupled or classical moment gives bound states without one. With potential V and exchange J, an s-wave superconductor has a state at E/Δ = cos(δ+ − δ−), tan δ± = πN0(V ± JS/2), whose particle and hole parts carry different phase shifts when V ≠ 0 [C-001].

The paper's reply (p. 10) is that strong asymmetry needs a specific tuning, yet all five defects show it. It computes no mixed case (E-07). Review calculation (two-band s++ T-matrix, paper's gaps and DOS ratio, symmetric bands, intraband on the large-gap sheet): πρU = 1.23, πρJ = 0.93 gives states at ±0.451 meV with weights 5.2 : 1. For states at 0.39 meV the ratio is about 3 at πρU = 0.7 and 13 at 2. Ratios of a few therefore need no fine tuning; very large ratios, as the type-II spectrum may require, need a strong potential. This shows possibility, not that such defects are present; it does not model the spatial patterns.

The paper also states that s± states from magnetic or nonmagnetic scatterers are expected below the small gap (E-10). Its SI Fig. 11(e) shows s± states near ±0.57 mV with magnetic intraband scattering. The exclusion of s and s± is therefore shown only for nonmagnetic defects (F-01), and the asymmetry cannot yet be assigned to unconventional pairing by itself (E-08).

*What would resolve it:* field dependence or spin-polarised STM on the same defects; s++ and s± calculations with both terms.

#### I-2: The pairing conclusion is stated more strongly than the evidence (F-02, F-03, F-04, F-05, E-05)

"Direct", "fully consistent" and "strong evidence" rest on a model. In it, the type-I comparison reproduces energies with chosen potentials, but the low/high peak-weight ratio is about 2 to 3 measured (depending on baseline) against 1.4 calculated (Figs. 2g, 4c), and circular Fermi surfaces cannot produce the twofold pattern (E-05, F-02). The narrower statement that stands: defect spectra are compatible with chiral d+id if the scatterers are nonmagnetic and intraband-dominated and pairing is singlet.

*What would resolve it:* a fit with stated residuals against an s-wave mixed-potential model of equal freedom, and a time-reversal-breaking measurement on this composition.

## 4. Minor and cosmetic points

- Type-II energy: text 450 µeV; measured peak plotted at 0.38–0.39 (Fig. 5f) and 0.36–0.37 mV (Fig. 5g); the plotted calculation, 0.42 mV, matches it within the peak width (C-06, E-06).
- QPI at 570, 190 and 0 µeV used 200 µV modulation, larger than Δ2, without quantified intensities: it is consistent with two gaps but weak confirmation; the two scales rest on point spectra (B-04).
- Contamination by magnetic ions: SI Sec. 4 reports no states at lower doping, also away from E_F, but shows only E_F maps; a contaminant specific to the x = 0.3 crystals is not excluded (D-03).
- The NMR study cited for singlet pairing also reports a Hebel–Slichter peak and concludes s-wave, for undoped charge-ordered CsV3Sb5 [C-005]; the paper does not discuss this (F-03, F-06).
- "Independent of the detailed form" of the potential: the paper's interband d+id calculation gives a symmetric pair (Fig. 3b) (E-04).
- A "type II" defect in SI Fig. 12e,f has its state below the small gap (C-09).
- Tc maximum in the cited bulk study is at x = 0.40, not 0.3 (A-04). Parent Tc and Hc2 values have no data shown (A-03).
- The µSR and two gap studies cited for "Ti-doped CsV3Sb5" concern Ta- or Nb-doped samples (F-07).
- Asymmetry recovery with distance is only partial in Fig. 2f (C-04). Defect densities are not given (D-02). Lower-doping absence shown at E_F only (C-10).
- The QPI gap assignment is an assumption (B-05). s+is is not excluded by absence of reports (E-12). "Both generate two symmetric states" holds only for some channels (E-09).
- Methods: kF1 = 1.79 nm⁻¹ appears to be the x = 0.06 value; the ξ scaling omits kF.
- Labels: SI figure cross-references are misnumbered; SI Fig. 4 says x = 0.6; [84] and [85] are the same paper.

## 6. References

Supports: [45], [19], [37]. Supports in part: [57], [27], [31], [75], [47], [88], [60]. Does not support the use made: [36], [33], [32] (abstract level for [32]). Record checks of 92 references with identifiers: one year mismatch ([12]); [86] has a correction notice; no retraction found.

## 7. Methods

Resolution calibration and raw-data display are sound. Gaps: no uncertainties or fit details; QPI modulation coarse; no defect selection rule or moment test; model lacks mixed scattering and uses a Fermi wave vector apparently from another doping; no data or code statement.

## 8. What would settle the open questions

Smallest decisive set first:

1. Magnetic-field dependence or spin-polarised STM on the bound states (I-1).
2. s++ and s± T-matrix fits with potential plus exchange, compared quantitatively with d+id (I-1, I-2).

Then: low-modulation QPI; shown in-gap grids at lower doping and a defect census; a time-reversal-breaking probe on x = 0.3 crystals; deposited data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: fully gapped | established |
| B-03: two energy scales | established |
| C-08: asymmetric bound states | established |
| D-01: defects are nonmagnetic | established in part |
| F-01: incompatible with s and s± | established in part |
| F-02: consistent with chiral order | established in part |
| F-03: strong evidence for chiral state | established in part |
| F-04: direct evidence of unconventional superconductivity | established in part |
| F-05: method established as phase-sensitive probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sn site | 1 | Supported | none | Medium |
| A-02 | No CDW at x=0.3 | 1 | Supported | none | High |
| A-03 | Tc and Hc2 at x=0.3 | 1 | Partially Supported | Minor | Medium |
| A-04 | Optimal doping | 1 | Partially Supported | Minor | Medium |
| B-01 | x=0.06 spectrum | 1 | Supported | none | High |
| B-02 | Fully gapped state | 1 | Supported | none | High |
| B-03 | Two energy scales | 2 | Supported | none | Medium |
| B-04 | QPI confirmation | 2 | Partially Supported | Minor | Medium |
| B-05 | Gap on the Γ pocket | 2 | Unsupported | Minor | Medium |
| C-01 | Type-I energies | 2 | Supported | none | Medium |
| C-02 | Twofold oscillating pattern | 2 | Supported | none | High |
| C-03 | Only inside the gap | 1 | Supported | none | High |
| C-04 | Asymmetry restored with distance | 2 | Partially Supported | Minor | Medium |
| C-05 | Type-II single state | 2 | Supported | none | High |
| C-06 | Type-II energy | 2 | Contradicted | Minor | High |
| C-07 | Type-II localized, no zero-bias weight | 1 | Supported | none | Medium |
| C-08 | Asymmetry at all defects | 2 | Supported | none | High |
| C-09 | Two defect types | 2 | Partially Supported | Minor | High |
| C-10 | Absent at lower doping | 2 | Partially Supported | Minor | Medium |
| C-11 | Defect below the surface | 1 | Supported | none | Medium |
| D-01 | Nonmagnetic defects | 2 | Partially Supported | Major | Medium |
| D-02 | Not ordinary Sn dopants | 2 | Partially Supported | Minor | Medium |
| D-03 | Not magnetic contamination | 2 | Partially Supported | Minor | Medium |
| E-01 | Anderson s++ | 1 | Supported | none | High |
| E-02 | Nonmagnetic s± | 1 | Supported | none | Medium |
| E-03 | d+id one-sided weight | 2 | Supported | none | Medium |
| E-04 | Independent of potential form | 2 | Contradicted | Minor | High |
| E-05 | d+id reproduces type I | 3 | Partially Supported | Major | Medium |
| E-06 | d+id reproduces type II | 2 | Supported | none | Medium |
| E-07 | Asymmetric YSR not generic | 2 | Unsupported | Major | Medium |
| E-08 | Asymmetry is intrinsic | 3 | Unsupported | Major | Medium |
| E-09 | Both impurity kinds symmetric in s± | 1 | Partially Supported | Minor | High |
| E-10 | s± states only below small gap | 2 | Contradicted | Major | High |
| E-11 | Normal-state DOS not the origin | 2 | Supported | none | Medium |
| E-12 | s+is unlikely | 2 | Unsupported | Minor | Medium |
| F-01 | Incompatible with s and s± | 3 | Partially Supported | Major | High |
| F-02 | Consistent with chiral | 3 | Partially Supported | Major | Medium |
| F-03 | Strong evidence for chiral state | 3 | Partially Supported | Major | High |
| F-04 | Direct evidence of unconventional pairing | 3 | Partially Supported | Major | Medium |
| F-05 | Method established | 2 | Partially Supported | Major | Medium |
| F-06 | Spin-singlet basis | 2 | Supported | none | High |
| F-07 | Related compound properties | 1 | Partially Supported | Minor | High |
| F-08 | Pressure µSR analogy | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Balatsky et al., RMP 78, 373 | full_text | confirmed |
| C-002 | Cai and Zhang, arXiv:2506.20842 | full_text | confirmed |
| C-003 | Deng et al., Nat. Mater. 23, 1639 | full_text | confirmed |
| C-004 | Yang et al., Sci. Bull. 67, 2176 | full_text | confirmed |
| C-005 | Mu et al., CPL 38, 077402 | full_text | confirmed |
| C-006 | Oey et al., PRMaterials 6, 074802 | full_text | confirmed |
| C-007 | Yan et al., CPL 41, 097401 | full_text | confirmed |
| C-008 | Guguchia et al., Nat. Commun. 14, 153 | full_text | confirmed |
| C-009 | Ménard et al., Nat. Phys. 11, 1013 | full_text | confirmed |
| C-010 | Maiti and Chubukov, PRB 87, 144511 | full_text | confirmed |
| C-011 | Zhong et al., Nature 617, 488 | full_text | confirmed |
| C-012 | Xie et al., Nat. Commun. 15, 6467 | abstract | confirmed |
| C-013 | Huang et al., Nat. Phys. 22, 1257 | abstract | confirmed |

All were read as arXiv versions.

## Appendix C: Limits of this review

- Published versions of the outside sources were not opened; findings that use them rest on preprints.
- References [56], [68], [69] and most background references were not read; [56] is cited with [57] for Eq. (4), which was checked through [57]. No finding relies on these; "all" covers the sources in Appendix B, two of them at abstract level.
- Plot values were read from the PDF figures; no raw data or code were available.
- The review's T-matrix check is on-site only, with symmetric bands and no thermal or modulation broadening; it was not run on the spatial patterns.
- No human has checked this review.
