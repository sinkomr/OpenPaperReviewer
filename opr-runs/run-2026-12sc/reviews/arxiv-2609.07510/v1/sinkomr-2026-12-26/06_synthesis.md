# Review of "Nearly Isotropic Vortex Solid in (La,Pr)3Ni2O7 Thin Films"

| | |
|---|---|
| Paper | arXiv:2609.07510v1 |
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

The paper measures resistance and tunnel-diode-oscillator (TDO) screening on bilayer nickelate films up to 34 T and reports that the ratio of in-plane to out-of-plane vortex melting fields falls to about 1 at low temperature, from which it infers an isotropic superfluid density carried partly by the dz2 (γ) band. The fall of the ratio on cooling is shown. The approach to 1 is an extrapolation, far less certain than the quoted ±0.1. The lowest in-plane field of the main film is plotted at 38 T, above the 34 T available, and has no corresponding arrow in the raw traces; within range the ratio is about 2.7 for that film and about 2 for the second. The step from an onset-field ratio to superfluid density also assumes a bulk, orbital-limited superconductor, which a film a few nanometres thick with Pauli-limited in-plane field is not shown to be.

**In plain language.** The authors ask whether this very thin superconductor behaves the same for magnetic fields along and across it. Their data show the difference shrinking as it gets colder, to about a factor of two within the fields they could reach. That it disappears comes from extending curves beyond the data. The conclusions about which electrons cause this therefore do not yet follow.

## 2. What the paper establishes

- Films with no visible intergrowths in the imaged region, zero resistance at 29.5 K and a screening onset at the same temperature (A-01, A-02, A-03).
- A 2D-type angular cusp of Tc near the transition (B-01).
- High-field TDO screening onsets for H∥c from 3 K, and for H∥ab from 15 K, with the H∥c region between onset and Hc2 narrowing on cooling (C-07; C-03 in part).
- The ratio of the two onset fields falls on cooling over the measured range (D-01).

Simultaneous transport and screening on one film in fields to 34 T is a useful dataset for a material in which diamagnetic data are scarce.

## 3. Main problems

### 3.1 Critical

#### I-1: The ratio is not shown to measure superfluid anisotropy (E-01, E-02)

γ = λc/λab is the anisotropic-GL result for a bulk, orbital-limited superconductor, and in that theory Hc2 has the same anisotropy. Here (a) near Tc the large ratio is set by film thickness, not mass anisotropy (at low temperature the film is several ξc thick, so this alone does not decide); (b) the paper says Pauli paramagnetism dominates the in-plane Hc2, and a Pauli cap can make fields look isotropic with anisotropic electrons; (c) the paper also invokes pancake and Josephson vortices, where this scaling fails. No penetration depth is measured.

#### I-2: The γ-band conclusion does not follow (E-03, E-04, E-05)

With no established isotropic superfluid density there is nothing for the γ band to explain, and no measurement here is band-resolved. The dz2 kz dispersion reported by ARPES follows the bilayer repeat, with weak coupling between bilayers [C-010], and published ARPES disagrees on how two-dimensional the other bands are [C-010, C-011]. TDO is a radio-frequency, dynamic measurement, so "thermodynamic evidence" is not what was obtained.

### 3.2 Major

#### I-3: The approach to 1 is a long extrapolation, shown with out-of-range points (D-02, C-03, D-03)

- Fig. 4 plots Hab = 38.0 ± 1.8 T at 10 K, "taken from Fig. 3(b)". The magnet reaches 34 T, the traces end at 34.5 T, and the 10 K trace carries no arrow. At 34.2 T it is still 9.6 kHz below the high-temperature trace; the arrows on the other traces correspond to 0.8–2.3 kHz.
- Without it, the lowest in-plane point of sample 1 is at 15 K (T/TM = 0.51), with ratio ≈ 2.7.
- The two lowest sample-2 ratios (1.33, 1.52), times that film's out-of-plane fields (26.3, 22.5 T), imply in-plane fields of 35.0 and 34.2 T. The lowest ratio clearly in range is about 2.
- The fitted curves end at 48 T and 40 T (ratio 1.2; text 1.1 ± 0.1). Refits by this review give about 0.8–1.3 depending on the functional form, so the ±0.1 understates the uncertainty. Order unity survives dropping the 38 T point (Eq. (1) then gives 1.2); the stated precision does not.

![TDO traces for in-plane field; the 10 K trace has not rejoined the background at the highest field](figures/fig3b_crop.png)

*What to look at: the darkest blue (10 K) trace stays below the others up to the right edge and has no arrow, while Fig. 4 assigns it 38 T. From Fig. 3(b) of Bian et al., arXiv:2609.07510v1; cropped.*

The narrower statement that stands: the ratio falls to about 2 at the lowest temperatures where both fields were reached, and empirical extrapolation suggests order unity at T = 0.

#### I-4: HTDO is assumed to be the melting field (C-02)

No departure threshold, frequency or drive is given. The 30 K reference is called normal-state, but the film at 30 K is far from its normal resistance (Fig. 2(b)). The earlier work cited for a "vortex depinning" onset [52] reports no depinning analysis [C-001].

#### I-5: Pancake vortices are not established (C-04, C-05)

An exponent of 1.7 does not identify pancakes: a cited source gets 1.5 from a three-dimensional lattice [C-004]. With the paper's ξc = 1.43 nm, ξc is about twice the Lawrence–Doniach crossover length s/√2 ≈ 0.73 nm, and earlier screening work on this material reports 3D-like vortex lines [C-001].

#### I-6: γ-band participation in pairing rests on cited ARPES, not on these data (E-07)

The melting data do not test which band pairs. There is support from outside them: Ref. [32] reports a γ-band gap on a 2 UC film of the same composition [C-009], while related films show the γ band below the Fermi level [C-011, C-012]. The narrower statement that stands: ARPES on films of this composition has reported a γ-band gap.

## 4. Minor and cosmetic points

- B-02: 90 T is extrapolated from data at T/Tc ≥ 0.86 and exceeds the 70.3 T Pauli value marked in the same panel.
- B-03: ξc = 1.43 nm does not follow from the stated formula (which gives 1.91 nm).
- B-04: dSC ≈ 5 nm against 6.8 nm does not confirm bulk superconductivity.
- B-05, C-01: rest on Supplemental Figs. S5 and S6, not available.
- C-06: nab ≈ 0.6 has ordinary thin-film and Pauli explanations; Ref. [57] is about paramagnetic effects in FeSe.
- C-08: the disorder explanation for sample 2 is untested.
- E-06: the γ-band gap of Ref. [32] is on a 2 UC La2.85Pr0.15Ni2O7 film [C-009], the composition of the cited growth [C-013], and Ref. [35] on (La,Pr,Sm) films [C-010]; neither is "the same films" as the 3 UC films measured here.
- Fig. 4 inset: the sample-1 point at T/TM = 0.88 matches no measured in-plane temperature, and how ratios were formed from unequal temperature grids is not stated.
- Error bars are described as field-measurement uncertainty; their origin is unclear.

## 6. References

Supports its use: [33], [34], [39], [41], [45], [53]. Supports in part: [32], [35], [58]. Does not support: [52] (depinning), [54] (pancake exponent), [57] (Josephson vortices). Could not access well enough: [46], [55], [56]. All 58 records with identifiers match; [13], [14], [33], [47] carry corrections whose content was not read.

## 7. Methods

Sound: simultaneous transport and screening; Eq. (1) fits reproduce from the plotted points. Gaps: unstated TDO criterion; points beyond the field range; no fit uncertainties; bulk scaling applied to a thin film; two films; no data statement.

## 8. What would settle the open questions

Smallest set: the second item for the Critical findings (I-1, I-2), the first for I-3.

1. TDO for H∥ab below 5 K in pulsed fields of at least 50–60 T, both films.
2. A thickness series, or direct λab and λc, to test whether the ratio reflects mass anisotropy.
3. State how the 38 T point and the low-temperature sample-2 ratios were obtained.
4. Frequency and threshold dependence of HTDO.
5. ARPES on 3 UC films from the growths measured here.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: melting phase diagram for both orientations | established in part |
| D-01: γHm falls on cooling | established |
| D-02: γHm approaches unity | established in part (order unity by extrapolation) |
| E-01: ratio tracks superfluid anisotropy | not established |
| E-02: nearly isotropic superfluid density | not established |
| E-03: irreconcilable with 2D bands | not established |
| E-04: γ band supplies interlayer weight | not established |
| E-05: thermodynamic evidence | not established |
| E-07: γ band participates in pairing | established in part (cited ARPES, not these data) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | phase purity | 1 | Supported | | Medium |
| A-02 | zero resistance 29.5 K | 1 | Supported | | High |
| A-03 | higher TM than earlier | 2 | Supported | | Medium |
| B-01 | Tinkham cusp | 1 | Supported | | High |
| B-02 | Hc2(0) values | 2 | Partially Supported | Minor | High |
| B-03 | coherence lengths | 1 | Partially Supported | Minor | High |
| B-04 | bulk nature | 2 | Partially Supported | Minor | Medium |
| B-05 | depairing channels | 2 | Cannot Evaluate | Minor | High |
| C-01 | match to 0.1% criterion | 1 | Cannot Evaluate | Minor | High |
| C-02 | HTDO is Hm | 2 | Partially Supported | Major | Medium |
| C-03 | phase diagram | 2 | Partially Supported | Major | High |
| C-04 | exponent range | 1 | Unsupported | Major | Medium |
| C-05 | pancake vortices | 2 | Unsupported | Major | Medium |
| C-06 | Josephson vortices | 2 | Unsupported | Minor | Medium |
| C-07 | liquid region shrinks | 1 | Supported | | Medium |
| C-08 | disorder broadens liquid | 2 | Partially Supported | Minor | High |
| D-01 | ratio falls | 2 | Supported | | High |
| D-02 | approaches unity | 3 | Partially Supported | Major | Medium |
| D-03 | generic isotropy | 3 | Unsupported | Major | High |
| E-01 | AGL relation | 2 | Unsupported | Critical | Medium |
| E-02 | isotropic superfluid | 3 | Unsupported | Critical | Medium |
| E-03 | irreconcilable with 2D | 3 | Unsupported | Critical | Medium |
| E-04 | γ band explanation | 3 | Unsupported | Critical | Medium |
| E-05 | thermodynamic evidence | 3 | Unsupported | Critical | High |
| E-06 | ARPES same films | 2 | Partially Supported | Minor | Medium |
| E-07 | γ pairing participation | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. [52] | full_text | confirmed |
| C-002 | Ref. [57] | full_text | confirmed |
| C-003 | Ref. [53] | full_text | confirmed |
| C-004 | Ref. [54] | abstract | confirmed |
| C-005 | Ref. [56] | abstract | confirmed |
| C-006 | Ref. [55] | abstract | confirmed |
| C-007 | Ref. [46] | abstract | confirmed |
| C-008 | Ref. [58] | abstract | confirmed |
| C-009 | Ref. [32] | full_text | confirmed |
| C-010 | Ref. [35] | full_text | confirmed |
| C-011 | Ref. [33] | full_text | confirmed |
| C-012 | Ref. [34] | full_text | confirmed |
| C-013 | Ref. [39] | full_text | confirmed |
| C-014 | Ref. [41] | full_text | confirmed |
| C-015 | Ref. [45] | full_text | confirmed |
| C-016 | Ref. [51] | full_text | confirmed |
| C-017 | Ref. [49] | abstract | confirmed |

## Appendix C: Limits of this review

- Supplemental Material (Figs. S3–S12, two-band model, HTDO details) was not supplied and not found.
- Read only as preprints: [32], [33], [34], [35], [39], [41], [45], [51], [53], [57].
- [46], [49], [54], [55], [56], [58] reached as abstracts only; [12], [13], [15] (theory) not read and not relied on.
- Plot values come from the vector paths of the PDF figures; raw data are not available.
- The crossover criterion ξc < s/√2 and the thin-film field formula are textbook results used from first principles or recall, not from a source opened here.
