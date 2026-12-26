# Review of "Detection of Competing Antiferromagnetic Interlayer Coupling in Bulk Ferromagnetic CrSiTe3 via ESR"

| | |
|---|---|
| Paper | arXiv:2612.22398v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports high-field ESR of CrSiTe3 and finds, besides the main ferromagnetic resonance, a weak second line about 1.6 T higher in field below about 50 K. It assigns this line to an out-of-phase precession of neighbouring layers and reads its offset as an antiferromagnetic interlayer exchange field of 0.76 T. The line and its linear frequency dependence are shown by the data. The assignment is not. In the paper's own model of two identical aligned layers, the out-of-phase mode has no net oscillating moment, so a uniform microwave field cannot excite it. A calculation made for this review shows that a piece of the same crystal lying with its c axis perpendicular to the field would give a line near the measured fields, using only the anisotropy taken from the main line; this is a candidate explanation, not a demonstrated one. Published neutron scattering finds the interlayer coupling to be ferromagnetic.

**In plain language.** The experiment sees two signals where one was expected. The authors explain the extra one as evidence that neighbouring atomic layers partly prefer to point in opposite directions. The explanation has a basic problem, because that kind of motion should be invisible to this measurement. A more ordinary cause, such as a tilted fragment of the sample, has not been ruled out.

## 2. What the paper establishes

- A main resonance that moves to lower field on cooling, with the fastest change below about 50 K (A-03, A-04), and a finite shift above TC (D-07).
- A second, weak line above g = 2 that moves up on cooling from about 50 K (A-06).
- Both lines follow linear frequency–field relations from 100 to 300 GHz at 19 K, with γ/2π of 28.7 and 28.4 GHz/T (A-07). The broadband coverage is good and makes the slopes well determined.
- Demagnetization in the stated geometry and standing spin waves cannot give the 1.6 T offset (B-02, B-04).
- In the DFT+U calculation, all three interlayer couplings move toward AFM between the 105 K and 28 K structures (E-03).
- The background facts cited on lattice distortions and on easy-axis ferromagnetism hold (F-04, F-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The second line is not shown to be an interlayer mode (B-05, B-06, C-03, D-01, D-04, D-06, D-11, F-03)

For two identical layers with moments aligned along H, the out-of-phase eigenvector has m1 = −m2. Its total transverse moment is zero, so it does not couple to a uniform microwave field, whatever the sign of the coupling (C-03). Resonance experiments on layered CrCl3 follow a parity selection rule of this kind [C-003]. In bulk rhombohedral CrSiTe3, with one Cr layer per primitive cell, such a layer-alternating pattern is also not a zone-centre excitation. Surfaces or stacking faults might give the mode a weak intensity, but the paper proposes no symmetry-breaking mechanism and gives no intensity estimate.

Equal γ for the two lines (B-05) does not show that they are two modes of one lattice: any other part of the same material has the same γ. For a thin plate with the field in its plane, H = HA/2 + √(HA²/4 + (ω/γ)²). With HA taken only from the main line, this gives the second line at 100 GHz to a mean of 0.05 T from 50 to 6 K, and at 19 K from 100 to 300 GHz to an rms of 0.09 to 0.20 T. It would also give the positive high-field intercept (HA/2 ≈ 0.5 T), the growth of the separation on cooling, and the apparent onset near 50 K, where HA becomes small and the lines merge. Easy-axis layered ferromagnets are known to shift to opposite sides for the two orientations [C-012]. The comparison assumes a plate-like piece and an isotropic g, and needs the piece close to 90°: at 100 GHz the calculated field falls by 0.09 T at 80° and 0.65 T at 60°. Published magnetization, with a hard-axis saturation field near 1.5 T at 2 K [C-001, C-009], would put such a line near 4.3 T, 0.2 T above Hr2 at 6 K. It does not show that such a piece exists. A holder line or a region with different stacking has not been excluded either. The paper states that the line recurs in samples of other thickness, which would count against an accidental piece, but those data are not shown (B-03).

![Data and tilted-piece calculation](figures/hr2_vs_tilted_piece.png)

*What to look at: the black and grey lines, which use no interlayer coupling, run close to the red second-line points. Redrawn by this review from values read from Figs. 2 and 3 of Mandal et al., arXiv:2612.22398v1; the lines are this review's calculation.*

Resolved by: angular dependence of both lines on one X-ray-verified crystal, a blank spectrum, and an intensity calculation.

#### I-2: The exchange field and the AFM interlayer component do not follow (D-02, D-03, D-05, D-08, D-09, D-10)

HE = −0.76 T is half a line separation, so it inherits I-1 (D-02, D-08). Independently of the assignment, the reading has two difficulties. First, neutron scattering gives a ferromagnetic interlayer coupling, Jc = −0.730(96) meV in one study's convention [C-001] and two small ferromagnetic terms in another [C-002]; both total about 0.6 to 0.7 meV per spin, equivalent to a splitting of roughly 16 to 19 T with the opposite sign, more than ten times the 1.52 T read from the two lines. Second, with 2|HE| = 1.52 T larger than HA = 0.94 T, the paper's model makes the aligned state unstable below about 0.6 T (D-03), while magnetometry shows a soft ferromagnet saturating near 0.4 T [C-006]. The statements that the crystal is close to A-type antiferromagnetism and that the AFM term likely drives the dimensional crossover have no separate evidence (D-09, D-10); the crossover study cited by the paper ties it to ferromagnetic interlayer correlations [C-008].

Resolved by: a spin Hamiltonian that gives the ferromagnetic ground state, the neutron dispersion and the resonance together.

### 3.2 Major

#### I-3: The sign of the interlayer coupling had been reported (F-01)

The introduction says existing probes do not access the sign and size of the coupling. Two neutron studies that the paper cites report ferromagnetic interlayer exchange [C-001, C-002]. The individual values differ between the two models, but the totals per spin are close (0.73 and 0.61 meV). How that net value divides among competing exchange paths remains open.

#### I-4: The DFT+U results do not yet support the ESR reading (E-02, E-06)

The calculation gives interlayer couplings of both signs; the quoted percentages follow from the values, and all three terms move toward AFM between the two input structures (E-03, supported as a statement about the calculation). Coordination numbers are not given, so the net coupling and the implied ground state cannot be computed. The largest interlayer term, Jz1 (presumably the nearest; the main text does not say), is AFM, whereas the neutron fits give only ferromagnetic interlayer terms [C-001, C-002]. The paper itself cautions that the ESR field cannot be identified with any single coupling, so agreement in trend adds little (E-06).

Resolved by: the supplement, the net coupling weighted by neighbour numbers, and a term-by-term comparison with neutron values.

## 4. Minor and cosmetic points

- A narrow line near 3.6 T from 281 to 146 K is not mentioned (A-01).
- No slope change at 200 K is visible (A-02); the largest dHr1/dT in the inset is nearer 39 K than 33 K (A-05).
- ∆H is printed as 1.52 T; Fig. 3 shows 1.62 ± 0.05 T (A-08).
- At 19 K and 100 GHz, Figs. 2 and 3 differ by up to 0.17 T, giving HA = 1.11 or 0.94 T (A-09, A-10).
- With E = −λM1·M2, the exchange field should be +λM, not −λM (C-01). Ferromagnetic coupling does give only one observable line, but because the second mode is silent; both eigenmodes exist for either sign (C-02).
- The cited work observed standing spin waves across 20 µm, not only submicron (B-04).
- Reference [19] does not report that interlayer exchange moves toward AFM with U (F-02).
- References [2] and [10] are the same article; [39] has unresolved placeholders; [33] is cited for a property of CrSiTe3 that it does not address.
- The supplement is missing, so A-11, B-01, B-03, E-01, E-04 and E-05 could not be evaluated.

## 6. References

[20] and [23] give ferromagnetic interlayer couplings, against the paper's statement that the sign was unknown. [19] does not support the U-dependence attributed to it. [24] supports resonance as a probe but its selection rule is not applied. [16], [36] and [47] support their use. [43] does not support the thickness statement. [8] and [29] could be read only as abstracts. [15] supports the negative thermal expansion and reports no canting measurement.

## 7. Methods

Sound: broadband measurements up to 300 GHz, a stated DFT strategy, and an explicit caution about comparing HE with calculated couplings. Gaps: no orientation check or angular dependence, no blank spectrum, no fits shown, no uncertainties on the headline values, no statement of the number of samples, a model without a drive term or stability check, no supplement and no data statement.

## 8. What would settle the open questions

1. **Smallest decisive set:** angular dependence of both lines on a single X-ray-verified crystal, with a blank-holder spectrum.
2. **Smallest decisive set:** an intensity and stability calculation for the proposed mode, with the symmetry breaking stated.
3. Spectra of the other thicknesses, and fits overlaid on the data.
4. Low-frequency resonance and fine-step M–H along c below 1 T.
5. Joint analysis with the neutron dispersion along [00L].
6. The supplement with DFT settings and coordination numbers.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: A second line appears near 50 K | established |
| B-06: Attribution after excluding alternatives | not established |
| D-01: The second line is an out-of-phase AFM exchange mode | not established |
| D-02: Value of the exchange field | not established |
| D-08: An AFM component is revealed and quantified | not established |
| E-02: Competing interlayer exchange network | established in part |
| E-03: Balance shifts toward AFM on cooling (in the calculation) | established |
| F-03: ESR as a probe of competing interlayer dynamics | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Line near g = 2 at high temperature | 1 | Partially Supported | Minor | High |
| A-02 | Slope change at 200 K | 2 | Unsupported | Minor | High |
| A-03 | Hr1 moves to lower field on cooling | 1 | Supported | — | High |
| A-04 | Stronger change below 50 K | 1 | Supported | — | Medium |
| A-05 | Strongest change at TC | 1 | Partially Supported | Minor | High |
| A-06 | A second line appears near 50 K | 2 | Supported | — | Medium |
| A-07 | Both branches are linear in frequency | 1 | Supported | — | High |
| A-08 | Constant separation of 1.52 T | 2 | Partially Supported | Minor | High |
| A-09 | Gyromagnetic ratio and anisotropy field | 1 | Partially Supported | Minor | High |
| A-10 | Magnetocrystalline anisotropy field | 1 | Partially Supported | Minor | Medium |
| A-11 | Origin of the distortions below 30 K | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Spin-flop excluded | 1 | Cannot Evaluate | Minor | Low |
| B-02 | Demagnetization is not the origin | 1 | Supported | — | High |
| B-03 | Same behaviour in other thicknesses | 2 | Cannot Evaluate | Minor | Low |
| B-04 | Standing spin waves excluded | 1 | Partially Supported | Minor | High |
| B-05 | One magnetic centre, so the lines are collective modes | 2 | Unsupported | Major | High |
| B-06 | Attribution after excluding alternatives | 2 | Unsupported | Critical | High |
| C-01 | Definition of the exchange field | 1 | Contradicted | Minor | High |
| C-02 | Ferromagnetic coupling gives no second resonance | 2 | Partially Supported | Minor | High |
| C-03 | Resonance condition of the second mode | 2 | Partially Supported | Major | High |
| D-01 | The second line is an out-of-phase AFM exchange mode | 3 | Unsupported | Critical | High |
| D-02 | Value of the exchange field | 3 | Unsupported | Critical | High |
| D-03 | Positive intercept as a threshold field | 2 | Unsupported | Major | High |
| D-04 | Opposite shift shows competition with anisotropy | 2 | Unsupported | Major | High |
| D-05 | Linearity and constant separation support weak AFM coupling | 3 | Unsupported | Major | High |
| D-06 | Both fields grow on cooling | 3 | Unsupported | Major | High |
| D-07 | Anisotropy above TC | 1 | Supported | — | Medium |
| D-08 | An AFM component is revealed and quantified | 3 | Unsupported | Critical | High |
| D-09 | AFM component responsible for the dimensional crossover | 3 | Unsupported | Major | High |
| D-10 | Proximity to an A-type antiferromagnet | 3 | Unsupported | Major | High |
| D-11 | The second line marks interlayer correlations | 2 | Unsupported | Major | High |
| E-01 | Intralayer exchange | 2 | Cannot Evaluate | Minor | Low |
| E-02 | Competing interlayer exchange network | 2 | Partially Supported | Major | Medium |
| E-03 | Balance shifts toward AFM on cooling | 2 | Supported | — | Medium |
| E-04 | Trend robust to U and spin-orbit relaxation | 2 | Cannot Evaluate | Minor | Low |
| E-05 | Agreement with Zhang et al. | 1 | Cannot Evaluate | Minor | Low |
| E-06 | Experiment and calculation agree | 3 | Unsupported | Major | High |
| F-01 | Nature of the interlayer coupling unresolved | 2 | Contradicted | Major | High |
| F-02 | U-dependence attributed to [19] | 2 | Unsupported | Minor | High |
| F-03 | ESR as a probe of competing interlayer dynamics | 2 | Unsupported | Critical | High |
| F-04 | Lattice distortions at two temperatures | 1 | Supported | — | High |
| F-05 | Earlier work: easy-axis ferromagnet | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. J. Williams, A. A. Aczel, M. D. Lumsden, S. E. Nagler, M. B. Stone, J.-Q. Yan, D. Mandrus, Magnetic correlations in the quasi-two-dimensional semiconducting ferromagnet CrSiTe3, Phys. Rev. B 92, 144404 (2015) | full_text | confirmed |
| C-002 | F. Zhu et al., Topological magnon insulators in two-dimensional van der Waals ferromagnets CrSiTe3 and CrGeTe3: toward intrinsic gap-tunability, Sci. Adv. 7, eabi7532 (2021) | full_text | confirmed |
| C-003 | D. MacNeill, J. T. Hou, D. R. Klein, P. Zhang, P. Jarillo-Herrero, L. Liu, Gigahertz frequency antiferromagnetic resonance and strong magnon-magnon coupling in the layered crystal CrCl3, Phys. Rev. Lett. 123, 047204 (2019) | full_text | confirmed |
| C-004 | R. Zivieri, L. Giovannini, F. Nizzoli, Acoustical and optical spin modes of multilayers with ferromagnetic and antiferromagnetic coupling, Phys. Rev. B 62, 14950 (2000) | abstract | confirmed |
| C-005 | N. Sivadas, M. W. Daniels, R. H. Swendsen, S. Okamoto, D. Xiao, Magnetic ground state of semiconducting transition-metal trichalcogenide monolayers, Phys. Rev. B 91, 235425 (2015) | full_text | confirmed |
| C-006 | B. Liu, Y. Zou, L. Zhang, S. Zhou, Z. Wang, W. Wang, Z. Qu, Y. Zhang, Critical behavior of the quasi-two-dimensional semiconducting ferromagnet CrSiTe3, Sci. Rep. 6, 33873 (2016) | full_text | confirmed |
| C-007 | L. N. Kapoor, S. Mandal, P. C. Adak, M. Patankar, S. Manni, A. Thamizhavel, M. M. Deshmukh, Observation of standing spin waves in a van der Waals magnetic material, Adv. Mater. 33, 2005105 (2021) | full_text | confirmed |
| C-008 | A. Ron, E. Zoghlin, L. Balents, S. D. Wilson, D. Hsieh, Dimensional crossover in a layered ferromagnet detected by spin correlation driven distortions, Nat. Commun. 10, 1654 (2019) | full_text | confirmed |
| C-009 | L. D. Casto et al., Strong spin-lattice coupling in CrSiTe3, APL Mater. 3, 041515 (2015) | full_text | confirmed |
| C-010 | J. Zhang et al., Unveiling electronic correlation and the ferromagnetic superexchange mechanism in the van der Waals crystal CrSiTe3, Phys. Rev. Lett. 123, 047203 (2019) | abstract | confirmed |
| C-011 | C. Kittel, On the theory of ferromagnetic resonance absorption, Phys. Rev. 73, 155 (1948) | abstract | confirmed |
| C-012 | J. Zeisner et al., Magnetic anisotropy and spin-polarized two-dimensional electron gas in the van der Waals ferromagnet Cr2Ge2Te6, Phys. Rev. B 99, 165109 (2019) | full_text | confirmed |
| C-013 | B. Khodadadi et al., Interlayer exchange coupling in asymmetric Co-Fe/Ru/Co-Fe trilayers investigated with broadband temperature-dependent ferromagnetic resonance, Phys. Rev. Applied 8, 014024 (2017) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement was not available (not in the arXiv record; no published version indicated).
- No raw data. Values from Figs. 2 and 3 were read from the images embedded in the PDF.
- [8], [29], [30] and [33] were read as abstracts only. Several other sources were read as arXiv versions, including ones on which findings rest ([16], [19], [20], [23], [24], [36], [43]).
- The tilted-piece comparison and the statement about zone-centre modes are this review's own reasoning, not published results about CrSiTe3.
