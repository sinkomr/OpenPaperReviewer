# Review of "Investigating the intrinsic anomalous Hall effect in MnPt3 topological semimetal"

| | |
|---|---|
| Paper | arXiv:2604.06619v1 (published as Phys. Rev. B 113, 134439; that version was not opened) |
| Notices on the paper | none found on the arXiv page or in the Crossref record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows MnPt3 films of four thicknesses on MgO, measures their magnetization and Hall effect, splits the anomalous Hall conductivity with a two-term scaling fit, and attributes the thickness dependence to strain. The films, the ferromagnetism and an anomalous Hall conductivity that rises with thickness (268 to 419 S/cm at 10 K) are shown. The fitted slope term, read as intrinsic, is probably the larger part, but its size and its identification as Berry curvature rest on a narrow fit range and untested assumptions. The main weakness is the last step: strain was never varied on its own, so the abstract's closing statement that strain is an effective way to tune band topology is not established. The displayed 50 nm Hall data are also not self-consistent.

**In plain language.** The researchers made thin metal films and measured how a current is deflected sideways by the film's magnetism. The deflection grows in thicker films. They say mechanical distortion of the crystal causes this, but thicker films differ in several other ways too, so the cause is not pinned down.

## 2. What the paper establishes

- Epitaxial, (001)-oriented films of four thicknesses with an ordered-phase reflection (A-01, A-03), with lattice parameters that change with thickness (A-04, A-05).
- Ferromagnetic order and an anomalous Hall signal that follows it (C-11), with a linear ordinary Hall response above TC (C-01).
- Anomalous Hall conductivity at 10 K that rises with thickness, closing arithmetically with the fit table (C-08), and a largest Hall angle of 0.74 degrees (C-10).
- Within the two-term model, an extrinsic term (skew scattering plus any impurity side jump) of 84-99 S/cm without a thickness trend (D-08), and a fitted slope that tracks the measured tetragonality (E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Strain as a way to tune band topology is not established (E-06)

Only thickness was varied. No film has a different strain at the same thickness, and no band structure was measured or calculated. Section III calls for films on substrates with other mismatches and for further theory, yet the abstract states that strain is an effective tuning method, and the conclusion calls it "one of the effective methods". The Hall data are not at fault here; the finding concerns this last inference, and its Critical rating is a judgement (Medium confidence). A strain-only series with band calculations or photoemission would settle it.

### 3.2 Major

#### I-2: The 50 nm Hall data contradict themselves (C-04)

With a positive ordinary coefficient, the total Hall resistivity at positive field must exceed the anomalous part. For 50 nm it does not: at +2.9 T the total is 0.410 against 0.470 anomalous at 200 K, and 0.159 against 0.196 at 300 K (+/-0.01 uOhm cm, Fig. 3g and 3k). Fig. 4a repeats the larger values. Whether this is a plotting error or affects the 10-60 K data used in the fits cannot be told from the preprint. The raw traces and the subtraction would settle it.

![Fig. 3 panels g and k for the 50 nm film](figures/fig3_g_k_50nm.png)

*What to look at: at 3 T the middle-green curves sit lower in the total panel (g) than in the anomalous panel (k). From Fig. 3 of Meng et al., arXiv:2604.06619v1; cropped to two panels and enlarged.*

#### I-3: The intrinsic and extrinsic split is weaker than stated (D-07, D-09)

The fit uses 10-60 K, where rho_xx squared grows by only 23-30 %, and extrapolates to zero. It needs constant magnetization and no phonon terms (skew or side jump), neither of which is shown. In a reviewer sensitivity test, a 1-2 % magnetization loss at 60 K raises the 20 nm slope from 180 to 191-202 S/cm, and a phonon skew term as large as the impurity one would move it by about 40 S/cm. The calculation the paper cites gives about 1200 S/cm at the Fermi level for bulk MnPt3 [C-001], several times the fitted 180-333 S/cm, and this gap is not discussed. The flat intrinsic points in Fig. 5d, e are the fit residual and add no test.

#### I-4: Strain is one candidate among several (E-01)

The slope correlates with tetragonality (r about 0.97, four points) and equally with log thickness (0.99). Chemical order, which the paper says also rises with thickness, TC and carrier density change too, and composition was not measured. The paper mentions order but keeps strain as most likely.

#### I-5: The quoted Curie temperatures are onsets (B-01)

The text says TC comes from derivatives, but the steepest M(T) slopes in Fig. 2 are near 228, 224 (second step 300), 302 and 300 K, against quoted 309, 329, 344, 344 K. Ferromagnetic order and a higher onset in thicker films stand; the numbers need a stated criterion.

## 4. Minor and cosmetic points

- Composition of the films not measured (A-02). Roughness only in the supplement (A-06).
- Bulk TC is given as about 390 K and then 344 K is called almost identical to it (B-03).
- Saturation fields of 0.06 and 0.14 T conflict with loops that saturate near 1 T (B-05).
- TC method agreement, in-plane anisotropy, order parameter, carrier density, Ms explanation and phase diagram rest on the missing supplement (B-02, B-04, E-03, C-03, D-05, D-13).
- The weak 400 K moment is not shown to be at interfaces (B-06). The 70 nm moment is about 15 % lower than the others (B-07).
- R0 sign (C-02); thickness ordering fails at 300 K (C-06); saturation only below about 40 K (C-07); Hall angle and conductivity differ in shape (C-09).
- Mechanism inference from the exponent (D-02); "sudden drop" above 60 K is a departure from linearity while rho_A still rises (D-04); residual presented as a finding (D-10); 67-80 % is model-dependent (D-12).
- The side-jump estimate (10 S/cm) uses a spin-orbit to Fermi energy ratio not justified for a 75 % Pt alloy [C-003 gives only the formula]; a ratio of 0.05-0.1 (recalled Pt energies, unverified) would give 50-100 S/cm. In the paper's form of the fit, impurity side jump falls in the extrinsic term [C-002], so the slope trend is unaffected (D-03).
- Eq. 3 has both signs reversed (D-11, cosmetic).
- Fermi-level shift not shown (E-04). The cited theory maximum is about 2500, not 2000 S/cm (E-05).
- The room-temperature Hall angle is not comparable to the cited CrPt3 films, which are larger by over an order of magnitude (F-03). The ranking over Mn-based films rests on one example (F-04). The Mn3Pt value was not verified (F-05).

## 6. References

[41] supports the CrPt3 conductivities, but not the MnPt3 theory number and contradicts the Hall-angle comparison. [56] supports the fit form under conditions the paper does not test, and places impurity side jump in the extrinsic term. [51] supports the side-jump formula, not the ratio. [58] supports in part the role of chemical order (abstract only). [37], [49] could not be judged from their abstracts; [46] and [23] could not be read.

## 7. Methods

Structural characterization and XRR are sound, and the resistivity-to-conductivity conversion closes with the fit table. Gaps: composition, TC criterion, Hall processing details and geometry uncertainty, Pt-cap conduction, fit range and assumptions, no independent strain variation, no data statement.

## 8. What would settle the open questions

1. Same-thickness films at different strain, with composition and order measured (smallest set for the Critical finding), plus band calculations for the strained cell.
2. Raw 50 nm Hall traces and the subtraction procedure.
3. A disorder series with magnetization-normalized fits and a phonon term.
4. A side-jump calculation for MnPt3.
5. The supplement, with Ms(T), order parameters and derivative plots.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: epitaxial films grown | established |
| B-01: TC rises to 344 K | established in part |
| C-11: Hall transport tracks magnetism | established |
| D-07: intrinsic AHC rises with thickness | established in part |
| D-08: extrinsic AHC thickness-independent | established |
| D-09: intrinsic mechanism dominates | established in part |
| E-01: strain causes the rise | established in part |
| E-06: strain tunes band topology | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial films | 1 | Supported | none | High |
| A-02 | Composition | 1 | Partially Supported | Minor | Medium |
| A-03 | Ordered phase | 1 | Supported | none | High |
| A-04 | Lattice parameters | 1 | Supported | none | Medium |
| A-05 | Strain value | 1 | Supported | none | High |
| A-06 | Roughness | 1 | Cannot Evaluate | Minor | High |
| B-01 | Curie temperature trend | 1 | Partially Supported | Major | Medium |
| B-02 | Agreement of TC methods | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | TC against bulk | 1 | Contradicted | Minor | High |
| B-04 | In-plane anisotropy | 1 | Cannot Evaluate | Minor | High |
| B-05 | Saturation fields | 1 | Contradicted | Minor | High |
| B-06 | Moment above TC | 2 | Unsupported | Minor | Medium |
| B-07 | Magnetization constant with thickness | 1 | Partially Supported | Minor | Medium |
| C-01 | Ordinary Hall in the paramagnet | 1 | Supported | none | High |
| C-02 | Carrier sign | 1 | Partially Supported | Minor | Medium |
| C-03 | Carrier density | 2 | Cannot Evaluate | Minor | High |
| C-04 | Extraction of rho_A | 1 | Contradicted | Major | High |
| C-05 | Maximum of rho_A | 1 | Supported | none | High |
| C-06 | rho_A with thickness | 1 | Partially Supported | Minor | High |
| C-07 | Saturation of AHC | 1 | Partially Supported | Minor | High |
| C-08 | AHC at 10 K | 2 | Supported | none | Medium |
| C-09 | Hall angle dependence | 1 | Partially Supported | Minor | High |
| C-10 | Largest Hall angle | 1 | Supported | none | High |
| C-11 | AHE tracks magnetism | 1 | Supported | none | Medium |
| D-01 | Power-law fits | 1 | Supported | none | Medium |
| D-02 | Both mechanisms from alpha | 1 | Partially Supported | Minor | Medium |
| D-03 | Side jump negligible | 2 | Unsupported | Minor | Medium |
| D-04 | Why the fit stops at 60 K | 1 | Contradicted | Minor | High |
| D-05 | Cause of the departure | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | Intrinsic AHC rises with thickness | 2 | Partially Supported | Major | Medium |
| D-08 | Extrinsic AHC thickness-independent | 2 | Supported | none | Medium |
| D-09 | Intrinsic mechanism dominates | 2 | Partially Supported | Major | Medium |
| D-10 | Intrinsic term temperature-independent | 1 | Partially Supported | Minor | High |
| D-11 | Conductivity form | 1 | Partially Supported | Cosmetic | High |
| D-12 | Intrinsic fraction | 2 | Partially Supported | Minor | High |
| D-13 | Phase diagram support | 1 | Cannot Evaluate | Minor | High |
| E-01 | Strain explains the rise | 2 | Partially Supported | Major | High |
| E-02 | Correlation with strain | 1 | Supported | none | Medium |
| E-03 | Order parameter rises | 1 | Cannot Evaluate | Minor | High |
| E-04 | Fermi-level shift | 2 | Unsupported | Minor | Medium |
| E-05 | Theory value for MnPt3 | 1 | Contradicted | Minor | Medium |
| E-06 | Strain as a tuning method | 2 | Unsupported | Critical | Medium |
| F-01 | Novelty | 1 | Supported | none | Low |
| F-02 | CrPt3 values | 1 | Supported | none | High |
| F-03 | Hall angle against CrPt3 | 2 | Contradicted | Minor | High |
| F-04 | Other Mn-based films | 2 | Unsupported | Minor | Medium |
| F-05 | Against Mn3Pt | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Markou et al. 2021 | full_text | confirmed |
| C-002 | Tian, Ye, Jin 2009 | full_text | confirmed |
| C-003 | Onoda et al. 2006 | full_text | confirmed |
| C-004 | Antonini et al. 1969 | abstract | confirmed |
| C-005 | Wierman, Kirby 1996 | metadata | unverified |
| C-006 | Kobayashi et al. 2022 | abstract | confirmed |
| C-007 | Liu et al. 2018 | metadata | unverified |
| C-008 | Chen et al. 2011 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement (Figs. S1-S17, Table S1) was not available: arXiv has no ancillary files and the publisher refused automated access.
- The published PRB version was not opened; findings apply to arXiv v1 and some may have been corrected there.
- [56] and [51] were read as preprints. [46], [23] were not read; repository copies of [46] and [58] are on hosts this session may not reach.
- Values read from figures carry the stated reading uncertainties. No raw data are available.
- The statement on Pt spin-orbit energy is recall and unverified.
- No search is exhaustive; the novelty claim rests on one search.
