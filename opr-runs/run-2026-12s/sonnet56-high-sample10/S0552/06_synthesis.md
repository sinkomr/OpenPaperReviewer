# Review of "Field-induced magnetic quantum phase transitions in a bilayer triangular lattice antiferromagnet K2Co2(HPO3)2(C2O4)(H2O)2"

| | |
|---|---|
| Paper | arXiv:2611.13532v1 |
| Notices on the paper | none found (arXiv listing, publisher page and Crossref record of the published version) |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 31P NMR on a powder of a Co2+ bilayer triangular-lattice antiferromagnet from 0.06 K and up to 26 T, and builds from it a phase diagram with a gapless ordered state below about 4 T (suggested to be a spin supersolid), a gapped ordered state from about 4 to 18 T with magnetization plateaus at 1/3 and 2/3, and a polarized state above 18 T. The measurements show a compound whose relaxation and spectra change strongly with field, with ordering-like anomalies between about 1.6 and 4 K at many fields and near-saturation by about 20 T. The specific assignments go well beyond this. The most serious problem is that the plateaus are read from a curve of dM/dH that has its maximum, not a minimum, at the claimed 1/3 plateau. The supersolid suggestion rests on gapless relaxation alone, which many states share. Several transition temperatures differ between figures, and both critical fields are drawn where no ordering temperature was measured.

**In plain language.** The authors used nuclear magnetic resonance to watch how the magnetism of a new cobalt compound changes as a magnet is turned up. The data do show that it changes a lot, and that some kind of magnetic freezing or ordering sets in a few degrees above absolute zero. They do not show the more exotic states named: the "steps" in magnetization are not visible as steps, and nothing singles out a supersolid. More direct measurements, above all of the magnetization itself, would settle most of this.

## 2. What the paper establishes

- **A field-tunable magnetic compound (D-12).** Spectra and relaxation change strongly between 0.5 and 26 T.
- **Two groups of 31P sites (D-01).** Two lines persist at 26 T from 1.6 to 30 K, a good control for separating site splitting from order.
- **Behaviour of the relaxation fits (C-08, D-02).** 1/T1 at 3 K is largest near 11.5 T; the activation parameter is roughly flat from 8 to 18 T and rises strongly above.
- **In part, activation at 10–11.5 T (C-05).** Over the windows drawn in Fig. 7b an activated form fits well and reproduces 7.73 K.
- **No large singlet gap (D-11).** Static moments appear at low field.
- **In part:** an ordering or freezing anomaly near 2 K at 0.5 to 2 T (B-04); near-linear 1/T1 at 2 T down to 0.4 K (B-05); spectral anomalies at 8 and 15.5 T (C-01); an S-shaped Δf(H) that nears saturation by about 20 T (D-03, D-04).

Methods done well: a wide range of temperature and field, field calibration with 27Al, the 26 T temperature series, and the stated caveats that the derivative is a guide to the eye and that the plateaus and supersolid need further measurements.

## 3. Main problems

### 3.1 Critical

#### I-1: The magnetization features and plateaus (D-06, D-04, D-05)

A plateau is a field range where M hardly changes, so dM/dH falls towards zero. In Fig. 8, dM/dH is at its largest at about 10 T, where M is near 1/3 of the 26 T value; Sec. VI reads that peak as stabilization of a fraction. Near 2/3 the minimum is shallow (about 63 % of the maximum). The features at 15.5 and 18 T are not established: the points flatten over 13.5–18 T and step up between 18 and 20 T, but by no more than the plotted ±0.04 bars allow, and a single featureless logistic step, fitted here, gives χ² = 3.6 for 11 degrees of freedom (the paper does not define the bars). The fractions themselves are crossings that any curve from 0 to 1 makes, and they assume saturation at 26 T and no Van Vleck term, although Δf still rises between 20 and 26 T and the Van Vleck term is a standard correction for Co2+ [C-003]. The paper calls the derivative a guide to the eye and asks for magnetization to verify the plateaus, but its introduction states that they are revealed. Magnetization of the powder, or of a crystal, to above 26 T with the linear term fitted would resolve it. The 1/3 and 2/3 plateaus are Critical; the slope changes and fraction values are Major.

### 3.2 Major

#### I-2: The spin-supersolid suggestion (B-06)

The only evidence is that 1/T1 has no gap at low field. Canted or incommensurate order, any state with a gapless mode, and frozen or disordered states share that. No spectrum resolves a spin structure and the exchange anisotropy is unknown. Ref. 39 does find gapless relaxation in the supersolid Y and V phases of Na2BaCo(PO4)2, but identifies them with spectra on oriented crystals [C-004]; ref. 41 concerns magnetization plateaus and does not discuss supersolids [C-005]. The paper words it as a suggestion and a candidate and says single crystals are needed, so the narrower statement stands: a gapless state that is compatible with a supersolid. Nothing favours it over the alternatives. The published abstract reads "suggesting the possible emergence of a spin supersolid phase" [C-016].

#### I-3: The low-field phase and its end at 4 T (B-04, B-05, B-07)

1/T1 peaks at 0.5, 1 and 2 T (the 2 T peak is weak); the abstract's range ends at 4 T, where the paper itself says the peak has disappeared. A width rise at 0.5 T, visible in Fig. 2a but not pointed out, supports static moments; long-range order is not separated from freezing. Linear relaxation is well shown at 2 T and at 4 T, where the paper says order has vanished; at 1 T there are four points over less than a factor of two in temperature. TN is never seen to decrease: it rises from 0.5 to 2 T, nothing is measured between 2 and 4 T or between 4 and 6 T, and the boundary drawn to zero at 4 T passes through no point. Specific heat from 0 to 6 T and 1/T1 to 0.06 K at several fields would resolve this.

#### I-4: Splitting from 6 to 18 T and the transition at 18 T (C-01, D-07)

At 1.6 K no resolved splitting is seen at any field from 6 to 18 T (Fig. 6a), though at 8 T that temperature is at the transition. Shoulders with temperature dependence are shown at 8 and 15.5 T only. At 18 T no ordering temperature is given, the spectrum is a single line, the gap does not close (about 9.5 K), and the derivative feature is not established (I-1). A polarized regime by 20 to 26 T is reasonable; its boundary is not located. Temperature series at 6, 10, 13.5 and 18 T with powder-pattern fits, and relaxation at 16 to 20 T below 0.5 K, are needed.

#### I-5: A gap over the whole range from 5 to 18 T (C-06)

The summary states a gap from 5 to 18 T. No 5 T data and no 6 T fit are shown. At 6 and 8 T the relaxation below about 1 K is a weak power law, and the 8 T fit stops at about 1.6 K. The activated fits from 8 to 18 T are good over the windows drawn in Fig. 7b, which span a narrow range of temperature. Fits at 5, 6 and 8 T down to 0.3 K would settle it.

## 4. Minor and cosmetic points

- A-01: the introduction says organic ligands separate the bilayers; Fig. 1a puts the oxalate inside each bilayer and K+ between them.
- A-02: the 2:1 weight of P1 and P2 is not quantified.
- A-03: β is not shown, and β ≈ 1 would not establish sample quality.
- A-04: refs. 31 and 32 concern edge-sharing honeycomb bonds, not Ising-like dimers [C-011, C-012].
- A-05 (cosmetic): high-field runs are said to reach 1.8 K; data are at 1.6 K.
- B-01: the Curie–Weiss fit starts at the Kn maximum and θCW depends on the window.
- B-02: powder broadening is not excluded, so the width rise does not rule out other ground states.
- B-03: the short-range-order label is plausible; the cited precedent was not found to support it [C-009].
- B-08: θCW/TN from the paper's numbers is 23 to 28, not 20.
- C-02: TN at 8 T is 2.0 ± 0.2 K in the text, but the spectra first split at 1.6 K (Figs. 4a, 9).
- C-03: no decrease of TN with field is shown (spectral values 1.6, 2.2, 3.0, 3.0, 4.0 K from 8 to 15.5 T); the paper itself calls the dome not well established.
- C-04: the two TN sets differ by about 1 K at 8, 10 and 15.5 T, within the ±0.5 K bars of Fig. 9; Fig. 9 also plots 3.1 K at 10 and 11.5 T where Fig. 5 marks 2.25 and 2.35 K.
- C-05: the fit windows (Fig. 7b) reach above the TN of Fig. 5; strictly below it, at 11.5 T, a T^5 law fits as well as activation [C-002]. State windows and uncertainties.
- C-07: the mechanism for the gap is not tested.
- D-03: Δf still rises by about 10 % from 20 to 26 T.
- D-08: the largest TN from splitting is at 15.5 T, not at 11.5 T as Sec. VI says; the 1/T1-based TN is largest at 10–11.5 T.
- D-09: refs. 15 and 42 do not address how rare a 2/3 plateau is [C-006, C-007].
- D-10: the plateaus of Rb2Co2(SeO3)3 are cited to works on other compounds [C-004, C-008].
- Reference list: the authors of ref. 5 and ref. 42 do not match the records [C-013, C-007]; ref. 36 was not found as cited [C-014].

## 6. References

Eleven references that claims rely on were on the reading list, and each has a file. Refs. 15, 42, 31, 32, 41 and 38 do not support the use made of them. Ref. 43 (preprint read) and ref. 39 do not concern the Rb compound they are cited for, although ref. 39 does support in part the comparison with a supersolid. Ref. 40 supports that dome-shaped field-induced order exists. Ref. 30 was reached only through its record, and ref. 37, the sole source for synthesis and structure, is unpublished.

## 7. Methods

- **Sample:** no diffraction, susceptibility, magnetization or specific heat is shown for a new compound.
- **Spectra:** the 26 T series is a good control; there is no powder-pattern model and few temperature series.
- **Relaxation:** wide coverage; β below TN, gap uncertainties and power-law comparisons are missing, and fit windows appear only as lines in Fig. 7b.
- **Transition temperatures:** no stated criterion, and several values at one field.
- **Magnetization proxy:** averaging, interpolation and error bars are not defined; no Van Vleck term.
- **Calibration:** field calibration is sound; temperature calibration is not described.
- **Availability:** no data or code statement.

## 8. What would settle the open questions

1. Magnetization of the same powder, or single crystals, at 0.5 K or below to above 26 T, with the Van Vleck term fitted. (Resolves I-1.)
2. Single-crystal NMR spectra and 1/T1 at low field, resolving the spin structure. (Resolves I-2.)
3. Specific heat from 0 to 14 T or higher, giving one set of TN values and the boundaries near 4 T.
4. Spectra against temperature at 6, 10, 13.5 and 18 T with simulated powder patterns.
5. Recovery curves, β(T), and 1/T1 to 0.3 K at 6 to 18 T, with fit windows and uncertainties stated.
6. Powder X-ray diffraction and publication of the structure.

Item 1 would resolve the Critical finding; items 2 and 3 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: ordering peak in 1/T1 from 0.5 to 4 T | established in part |
| B-05: gapless excitations in the low-field ordered state | established in part |
| B-06: spin-supersolid phase suggested | established in part |
| B-07: quantum phase transition at about 4 T | established in part |
| C-01: clear splittings 6 to 18 T, second ordered phase | established in part |
| C-06: spin gap from 5 to 18 T | established in part |
| D-04: slope changes at 10, 15.5 and 18 T | established in part |
| D-05: first two features at 1/3 and 2/3 of saturation | established in part |
| D-06: 1/3 and 2/3 magnetization plateaus | contradicted |
| D-07: transition to the polarized state at 18 T | established in part |
| D-12: a platform for field-induced phases | established |

"Established in part" covers the narrower statement given in each claim block; for D-05 that is only the two Δf values, not two physical features.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | what separates the bilayers | 1 | Contradicted | Minor | High |
| A-02 | 2:1 spectral weight | 1 | Partially Supported | Minor | Medium |
| A-03 | β ≈ 1 and sample quality | 1 | Unsupported | Minor | Medium |
| A-04 | imported Ising-like dimer couplings | 1 | Unsupported | Minor | High |
| A-05 | lowest temperature at high field | 1 | Contradicted | Cosmetic | High |
| B-01 | Curie–Weiss temperature | 2 | Partially Supported | Minor | Medium |
| B-02 | linewidth excludes dimerization or spin liquid | 2 | Unsupported | Minor | Medium |
| B-03 | short-range-order regime | 2 | Partially Supported | Minor | Medium |
| B-04 | ordering peak from 0.5 to 4 T | 2 | Partially Supported | Major | Medium |
| B-05 | linear-in-T relaxation and gapless excitations | 2 | Partially Supported | Major | Medium |
| B-06 | spin supersolid | 3 | Partially Supported | Major | Medium |
| B-07 | quantum phase transition at 4 T | 2 | Partially Supported | Major | High |
| B-08 | frustration ratio | 1 | Partially Supported | Minor | High |
| C-01 | clear line splittings from 6 to 18 T | 2 | Partially Supported | Major | Medium |
| C-02 | TN from the spectra | 1 | Partially Supported | Minor | High |
| C-03 | a domed TN | 2 | Unsupported | Minor | High |
| C-04 | agreement of the two TN determinations | 1 | Partially Supported | Minor | Medium |
| C-05 | thermally activated relaxation and the 11.5 T gap | 2 | Partially Supported | Minor | Medium |
| C-06 | a gap from 5 to 18 T | 2 | Partially Supported | Major | High |
| C-07 | why the high-field state is gapped | 2 | Unsupported | Minor | Medium |
| C-08 | field dependence of 1/T1 at 3 K | 1 | Supported |  | High |
| D-01 | site origin of the two lines at 26 T | 1 | Supported |  | High |
| D-02 | gap against field | 2 | Supported |  | Medium |
| D-03 | saturation from 20 to 26 T | 2 | Partially Supported | Minor | High |
| D-04 | three slope changes | 2 | Partially Supported | Major | Medium |
| D-05 | the features as 1/3 and 2/3 of saturation | 3 | Partially Supported | Major | Medium |
| D-06 | 1/3 and 2/3 magnetization plateaus | 3 | Contradicted | Critical | High |
| D-07 | transition to the polarized state at 18 T | 2 | Partially Supported | Major | Medium |
| D-08 | phase diagram consistent with fluctuations | 2 | Contradicted | Minor | Medium |
| D-09 | rarity of the 2/3 plateau | 2 | Unsupported | Minor | High |
| D-10 | plateaus of Rb2Co2(SeO3)3 | 1 | Unsupported | Minor | Medium |
| D-11 | no spin-gapped dimer ground state | 2 | Supported |  | Medium |
| D-12 | a platform for field-induced physics | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yamada and Sakata, J. Phys. Soc. Jpn. 55, 1751 (1986) | metadata | unverified |
| C-002 | Ambika et al., arXiv:2211.05921 | full_text | confirmed |
| C-003 | Susuki et al., Phys. Rev. Lett. 110, 267201 (2013) | full_text | confirmed |
| C-004 | Ref. 39: Xu et al., Phys. Rev. B 112, 125163 (2025) | full_text | confirmed |
| C-005 | Ref. 41: Sakai and Nakano, Phys. Rev. B 83, 100405 (2011) | full_text | confirmed |
| C-006 | Ref. 15: Li et al., Sci. Rep. 5, 16419 (2015) | full_text | confirmed |
| C-007 | Ref. 42: Momoi, Sakamoto and Kubo, Phys. Rev. B 59, 9491 (1999) | full_text | confirmed |
| C-008 | Ref. 43: Fu et al., arXiv:2501.09619 | full_text | confirmed |
| C-009 | Ref. 38: Cui et al., Science 380, 1179 (2023) | full_text | confirmed |
| C-010 | Ref. 40: Cui et al., Phys. Rev. Materials 2, 044403 (2018) | full_text | confirmed |
| C-011 | Ref. 31: Winter, J. Phys. Mater. 5, 045003 (2022) | full_text | confirmed |
| C-012 | Ref. 32: Liu and Kee, Phys. Rev. B 107, 054420 (2023) | full_text | confirmed |
| C-013 | Ref. 5 record: Chubukov and Jolicoeur, Phys. Rev. B 46, 11137 (1992) | metadata | unverified |
| C-014 | Ref. 36 closest record: Plumer and Mailhot, Physica A 222, 437 (1995) | metadata | unverified |
| C-015 | Ref. 30: Xu et al., Chem. Mater. 36, 4157 (2024) | metadata | unverified |
| C-016 | Published version of the paper, Chin. Phys. B 35, 127602 (2026), abstract | abstract | confirmed |
| C-017 | Ref. 37: Lu, Yin and Wang, to be published | none | unverified |

## Appendix C: Limits of this review

- Version v1 was reviewed. The published version (Chin. Phys. B 35, 127602) was readable only as an abstract [C-016]; it may have changed what is criticised here.
- No supplementary material exists and no data are available. Numbers quoted as read or refitted come from the vector drawings and renders of the figures; they carry reading errors and are not the authors' data.
- The refits and the logistic-fit test are this review's own estimates and use the plotted error bars or unweighted residuals. Gap fit windows were read from the lines drawn in Fig. 7b.
- Ref. 37 is unpublished and was not reached [C-017]; the sources C-001, C-013, C-014 and C-015 (ref. 30) were reached only as records. All are marked unverified, and no verdict rests on them.
- Preprint versions were read for refs. 31, 32, 38, 39, 40, 41, 42 and 43.
- The literature search was targeted, not exhaustive.
