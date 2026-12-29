# Review of "Insights into the Interlayer Dzyaloshinskii-Moriya Interaction in Epitaxial Co/Ir/Co/Pt Heterostructures"

| | |
|---|---|
| Paper | arXiv:2612.21836v1 (14 Dec 2026) |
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

The paper reports a perpendicular-loop shift in MBE-grown Co/Ir/Co/Pt that depends on Ir thickness, attributes it to interlayer Dzyaloshinskii-Moriya interaction (IL-DMI), and supports this with simulations, first-principles calculations and in-plane loops. The measurements of a shift that flips with the top-layer magnetization, and that changes sign between 0.45 and 0.60 nm of Ir, hold. The attribution to IL-DMI, and so the reversal of the DMI vector, is not yet established. The main reason is that symmetric interlayer exchange acting through a bottom-layer easy axis tilted by less than about 2° could give the same observations, and neither the tilt nor the exchange coupling was measured. Oscillation beyond one sign change is not resolved, the simulations do not match the measured fields quantitatively, and Figs. S1–S5 were not available.

**In plain language.** Two thin magnetic films separated by iridium influence each other, and the strength and direction of that influence change with the iridium thickness. That change is measured. Whether it comes from the special "twisting" interaction the paper names, or from the ordinary interaction combined with a very slightly tilted magnet, is not settled. Measuring that tilt and the ordinary interaction would decide it.

## 2. What the paper establishes

- At Ir 0.6 nm the bottom layer's loop shifts by about 4–5 mT in opposite directions for the two top-layer states, and the local shift follows the top-layer domains (B-01).
- At Co 1.4 nm the bias is +20 mT at 0.3 nm, −4.5 mT at 0.6 nm, and near zero from 2.4 nm (C-01, C-05).
- The top Co layer has a two-fold in-plane anisotropy (A-03).
- The top layer's easy-axis loop is shifted at 1.5 nm and not at 2.1 nm (F-01).
- Within the two-layer model, D_y sets an odd bias, antiferromagnetic coupling gives a larger bias than the IL-DMI field and ferromagnetic a smaller one, and bottom-layer reversal can cancel an in-plane bias (D-01, D-02, F-06).

Methods done well: a stepped spacer that puts all Ir thicknesses in one growth; both top-layer states and domain imaging at one thickness; an unshifted comparison region for the in-plane loops; a stated caveat that simulation parameters are effective ones.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The IL-DMI origin is not separated from exchange through a tilted axis (B-02, C-04, D-05, F-02)

The measured signature, a bias odd in the top magnetization, is shown. A bottom easy axis tilted by θ toward x converts an in-plane exchange field B_J = J/(M_s t) into a perpendicular loop shift of −B_J tan θ. With assumed M_s = 1.4 MA/m, t = 1.4 nm and |J| = 0.3–1.5 mJ/m², the measured 1.9–4.5 mT needs θ between about 0.1° and 1.7°; 20 mT needs about 1.1° at |J| = 2 mJ/m². These are estimates, not measurements of this sample. Tilted axes in wedge or obliquely grown films are documented [C-009, C-010]. The paper's own Ir micro-wedge along x breaks the symmetry that would forbid one, although the bottom Co is grown before the Ir and could feel it only through its upper interface. The simulations have exactly perpendicular and in-plane axes, so they cannot test this (D-05). Reversing the bottom layer also reverses its tilted in-plane component, so the described control has the same outcome for both mechanisms (F-02). Sputtered Co/Ir/Co has antiferromagnetic coupling peaks near 0.6 and 1.35 nm [C-008], close to where the negative bias is largest; that correspondence is a hypothesis to test, since this sample's J is unknown (C-04). Resolution: measure J(d_Ir) and the tilt on the same steps. The IL-DMI reading would be favoured if J·tan θ falls well short of the bias.

#### I-2: Only one sign change is resolved, not repeated oscillation (C-02, C-03)

From 0.9 to 2.25 nm the ten points lie between −0.2 and −1.9 mT, mean −1.2, standard deviation 0.5 mT, with ±1 mT bars. The data support a non-monotonic, decaying bias with one reversal. Resolution: repeated scans with smaller uncertainty.

#### I-3: DFT reproduces the sign change only marginally and elsewhere (E-01)

Calculated D_y is +2.6 meV at 0.47 nm, about zero at 0.70 nm, and negative only at 1.42 nm (−0.08 meV, 3% of the maximum, no convergence estimate). The measured bias reverses between 0.45 and 0.60 nm. The decaying oscillation is reproduced; the reversal is not shown to be.

#### I-4: D_x, D_y and the simulation do not agree with the measured fields (F-03, F-04)

| Quantity at 1.5 nm | Measured (read from figures) | Simulated |
|---|---|---|
| Easy-axis shift, top layer | +1.7 ± 0.3 mT | +3.3 mT |
| Hard-axis shift, top layer | −11 ± 1 mT | −3.5 ± 1 mT |
| Perpendicular bias, bottom layer | −1.9 ± 1 mT (Co 1.4 nm) | −4.5 mT |
| Hard-axis saturation half-width | about 47 mT | about 20 mT |

The model uses D_x = D_y, yet the measured hard-axis shift is about six times the easy-axis one. The paper's DFT symmetry allows D_y only, and Fig. S5, which includes hard-axis loops for both bottom states, is not supplied; the text does not say whether that shift reverses. The loop asymmetries agree qualitatively; "quantitatively well" does not hold, and "account for the loop shifts" (abstract) holds for their signs only.

![Measured Fig. 7 above simulated Fig. 8](figures/fig7_vs_fig8.jpg)

*Compare the field axes and the position of the hard-axis (panels c and d) zero crossings. From Figs. 7 and 8 of Oleś et al., arXiv:2612.21836v1; cropped, rescaled, stacked and labelled for this review.*

## 4. Minor and cosmetic points

- The proposal that the bottom layer flips during the in-plane sweep at 2.1 nm is hedged and not tested: the layer was not monitored, its coercivity of tens of mT exceeds the ±20 mT easy-axis sweep, and the perpendicular measurement, with the top layer held, also finds no bias there. Record the polar signal during the sweep (F-05).
- LEED does not show interface sharpness or Ir continuity below two monolayers (A-01).
- Figs. S2–S5 carry the spin-reorientation, anisotropy-range and rotated-substrate statements and were not available (A-02, A-04, A-05).
- The micro-wedge is inferred, not measured (A-06).
- Local-domain loops are said to match but are not shown (B-03).
- The contrast with monotonic decay compares different spacers; one source says quasi-monotonic (C-06).
- [22]–[24] could not be read for sign behaviour (C-07). A sign change of IL-DMI with spacer thickness was already reported for Co/Ag/Co [C-001], which the paper cites; the comparison should say so (C-08).
- The formula B_EB = B_D/(1+Jδ), offered as a qualitative picture, gives the direction of the IEC effect but not Fig. 4(d)'s values: 3 against 2.0 mT at J = 0, and the wrong trend with antiferromagnetic |J| (D-03).
- J up to 1.0 µeV exceeds K_x^top = 0.5 µeV, so "weaker than the anisotropy terms" holds only for the other two terms (D-04).
- The B_EB formula has its branch labels reversed (D-06, cosmetic).
- The transverse-signal diagnostic is shown only within the model and only cleanly in the easy-axis geometry (F-07).
- "Platform for tailoring" rests on one sample (G-01).
- Fig. 8 panel titles say K_z^top where the caption says K_z^bot. The 1.5 nm bias (−1.9 mT) is called "pronounced". A sentence on p. 5 is broken ("is or by domain nucleation"). The result of the Co(3 nm)/Ir/Co(0.9 nm) control is missing from p. 4 (the supplement gives it).
- Reference [9] should read Science 323, 915 (2009) [C-014]. Reference [19] prints the first author as Lin; the record gives Li [C-010].

## 6. References

[16] supports a narrower statement (quasi-monotonic, Pt spacer); [17] supports it. [20] could not be judged from its abstract. [22]–[24] support that oscillation was reported; whether signs changed could not be checked. [29] reports an earlier sign change. Sources brought in by the review: C-008, C-009, C-012 and C-016.

## 7. Methods

The loop-shift design is sound for showing an odd shift; it lacks both polarities across the thickness series, repeats and a defined error bar. The main gap is the absence of tilt and J measurements. The in-plane study lacks monitoring of the bottom layer. Growth controls are well designed but not supplied. The model and DFT are simplified as the paper states, and do not match measured field scales. Data are available only on request.

## 8. What would settle the open questions

Items 1 and 2 are the smallest set that would resolve the central Major finding.

1. J(d_Ir) on the same Ir steps.
2. Bottom-layer easy-axis tilt per step (in-plane-field dependence of the loop shift, or anomalous Hall), or a control with Ir grown at normal incidence or with rotation.
3. Both top-layer polarities and repeated loops across the thickness series.
4. Hard-axis shift for both bottom states, and a polar signal during in-plane sweeps at 2.1 nm.
5. A simulation with a tilted axis, fitted to measured fields.
6. Figures S1–S5 and convergence tests for the DFT.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: loop shift flips with top magnetization | established |
| B-02: direct evidence of IL-DMI | established in part |
| C-01: +20 and −5 mT extremes with sign change | established |
| C-03: damped oscillation with sign reversal | established in part |
| C-04: DMI vector reverses | established in part |
| D-02: IEC enhances or reduces the bias (model) | established |
| D-05: IL-DMI necessary and sets the sign | established in part |
| E-01: DFT reproduces oscillation and sign change | established in part |
| F-01: reciprocal in-plane bias | established |
| F-03: non-zero D_x and D_y | established in part |
| F-06: bias can cancel at finite IL-DMI (model) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxy and crystalline quality | 1 | Partially Supported | Minor | Medium |
| A-02 | Spin-reorientation thickness | 1 | Cannot Evaluate | Minor | High |
| A-03 | In-plane uniaxial anisotropy | 1 | Supported | none | High |
| A-04 | Anisotropy over the whole PMA range | 1 | Cannot Evaluate | Minor | High |
| A-05 | Easy axis follows the Ir gradient | 2 | Cannot Evaluate | Minor | High |
| A-06 | Micro-wedge as cause | 2 | Unsupported | Minor | Medium |
| B-01 | Loop shift changes sign with top-layer magnetization | 2 | Supported | none | High |
| B-02 | Direct evidence of IL-DMI | 2 | Partially Supported | Major | Medium |
| B-03 | Domain loops match saturated loops | 1 | Unsupported | Minor | High |
| C-01 | Extremes of the bias | 2 | Supported | none | Medium |
| C-02 | Further oscillations | 2 | Unsupported | Major | Medium |
| C-03 | Damped oscillatory dependence with sign reversal | 2 | Partially Supported | Major | Medium |
| C-04 | D reverses direction | 2 | Partially Supported | Major | Medium |
| C-05 | Negligible beyond 2.3 nm | 1 | Supported | none | High |
| C-06 | Contrast with monotonic decay | 2 | Partially Supported | Minor | Medium |
| C-07 | Earlier oscillation studies saw no sign change | 2 | Cannot Evaluate | Minor | Low |
| C-08 | Novelty of the sign change | 2 | Partially Supported | Minor | High |
| D-01 | IL-DMI mainly sets the bias in the model | 1 | Supported | none | High |
| D-02 | IEC enhances or reduces the bias | 2 | Supported | none | High |
| D-03 | Analytic explanation | 2 | Partially Supported | Minor | Medium |
| D-04 | Parameter regime | 1 | Partially Supported | Minor | High |
| D-05 | IL-DMI necessary and fixes the sign | 2 | Partially Supported | Major | High |
| D-06 | Definition of the bias field | 1 | Contradicted | Cosmetic | High |
| E-01 | DFT reproduces oscillation and sign change | 2 | Partially Supported | Major | High |
| F-01 | Reciprocal in-plane bias | 2 | Supported | none | Medium |
| F-02 | Reversal confirms IL-DMI origin | 2 | Unsupported | Major | Medium |
| F-03 | D has two non-zero components | 2 | Partially Supported | Major | Medium |
| F-04 | Quantitative reproduction | 2 | Contradicted | Major | High |
| F-05 | Why the bias vanishes at 2.1 nm | 2 | Unsupported | Minor | Medium |
| F-06 | Simulated cancellation | 1 | Supported | none | High |
| F-07 | Transverse signal as discriminator | 2 | Partially Supported | Minor | Medium |
| G-01 | Platform for tailoring | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Arregi et al., doi:10.1038/s41467-023-42426-9 | full_text | confirmed |
| C-002 | Avci et al., doi:10.1103/PhysRevLett.127.167202 | full_text | confirmed |
| C-003 | Zhao et al., doi:10.1063/5.0189347 | abstract | confirmed |
| C-004 | Zhou et al., doi:10.1021/acsnano.2c11875 | abstract | confirmed |
| C-005 | Liang et al., doi:10.1021/acs.nanolett.3c02607 | abstract | confirmed |
| C-006 | Gao and Liu, doi:10.1063/5.0177502 | abstract | confirmed |
| C-007 | Lin et al., doi:10.1021/acsmaterialslett.3c01376 | abstract | confirmed |
| C-008 | Liu, arXiv:1806.05961 | full_text | confirmed |
| C-009 | You et al., arXiv:1409.0620 | full_text | confirmed |
| C-010 | Li et al., doi:10.1103/PhysRevApplied.20.024032 | full_text | confirmed |
| C-011 | Seki et al., doi:10.1088/1361-6463/adbd4f | full_text | confirmed |
| C-012 | Huang et al., doi:10.1103/PhysRevMaterials.9.L051401 | abstract | confirmed |
| C-013 | Lee et al., doi:10.1103/PhysRevB.66.172409 | abstract | confirmed |
| C-014 | Mühlbauer et al., doi:10.1126/science.1166767 | full_text | confirmed |
| C-015 | Matthies et al., doi:10.1103/PhysRevResearch.6.043158 | full_text | confirmed |
| C-016 | Yakushiji et al., doi:10.1063/1.4977565 | abstract | confirmed |

## Appendix C: Limits of this review

- Figures S1–S5 were not supplied (only the supplement's text).
- Background references were not read; C-003 to C-007, C-012, C-013 and C-016 were read as abstracts only. Full texts of [22]–[24] and [20] were not available.
- Values were read from rendered figures; no raw data are public.
- Crossref lists a correction (2023) to C-010; it was not read, and the preprint was used.
- The tilt estimate uses assumed M_s and J ranges, not values measured on this sample.
- A paper-wide priority search for earlier IL-DMI sign reversals was not exhaustive.
