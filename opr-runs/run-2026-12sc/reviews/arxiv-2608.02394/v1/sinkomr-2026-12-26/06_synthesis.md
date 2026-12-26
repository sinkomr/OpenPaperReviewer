# Review of "Emergence of Double-Dome Superconductivity in the Pressurized Dirac Semimetal BaMg2Bi2"

| | |
|---|---|
| Paper | arXiv:2608.02394v1 (published version doi:10.1002/aelm.202500806, not opened) |
| Notices on the paper | none found on arXiv or in the Crossref record; publisher page not reached |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistivity, Hall effect and x-ray diffraction on BaMg2Bi2 to about 33 GPa, with calculations, and concludes that superconductivity forms two domes: one tied to a Lifshitz (Fermi-surface topology) transition, one to a change from the P-3m1 to a Pnma structure. The pressure series of resistive transitions, the Hall sign change and the appearance of new x-ray peaks near 11 GPa stand. The link to a Lifshitz transition does not: the Hall sign changes near 1.4 GPa, where no feature in Tc is resolved, and no quantity ties it to the onset maximum at 4.5 GPa. The two domes are clear only in the onset temperature, which at some pressures is set by upper steps in the transitions, and elemental bismuth (from the Bi flux or sample degradation) has not been excluded as a source of signals at these temperatures.

**In plain language.** The authors squeezed a crystal and found that the temperature at which its electrical resistance drops goes up, down, up and down again. The measurements show this most clearly for the first hint of the drop, much less for the point where resistance reaches zero. The explanations offered for the two humps are not yet shown, and a common leftover from crystal growth, bismuth metal, should be ruled out first.

## 2. What the paper establishes

- Resistive superconducting transitions, reaching zero resistance at most pressures, across 1.1 to 32.8 GPa, moving with pressure (B-01) and suppressed by magnetic field (B-08); zero-resistance temperatures highest near 5.6 to 10.4 GPa (B-03).
- A Hall sign change between 1.1 and 1.7 GPa (D-01).
- New x-ray reflections and a 10 % volume step between 10.2 and 10.9 GPa at room temperature (C-01, C-03), with no such change from 3.9 to 10.2 GPa (C-07).
- Calculations in which Pnma has lower enthalpy above about 5 GPa (C-05), and Bi p states dominate near the Fermi level (D-03, D-06).
- The cited ambient-pressure surface superconductivity and Dirac states (A-01, A-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The first dome is not shown to follow from a Lifshitz transition (E-01)

The Hall coefficient changes sign between 1.1 and 1.7 GPa (Fig. 4d). The onset Tc is 5.00 K at 1.1 GPa and 4.97 K at 2.5 GPa, and the onset maximum is at 4.5 GPa (Fig. 7); the zero-resistance temperature rises smoothly (2.30, 2.98, 4.45 K at 1.1, 2.5, 4.5 GPa). The calculations show Fermi pockets changing somewhere between 0 and 5 GPa (Figs. 5, 6a) without locating a transition. No comparison of the density of states at the Fermi level with Tc, coupling estimate or correlation between Tc and carrier density connects the two. The paper's phase-diagram section says "possibly associated", but the abstract says "demonstrates". A multiband system can change Hall sign without any topology change. Fine-grid calculations and Hall and Tc measurements at the same pressures from 1 to 5 GPa would decide it.

### 3.2 Major

#### I-2: The quoted onset temperatures may not be intrinsic; elemental Bi is not excluded (B-02, B-04)

The crystals come from Bi flux [C-001] and are air sensitive, and the paper reports no test for elemental Bi and no magnetic or thermodynamic probe. Bi superconducts near 7 K from about 3 GPa and near 8 K above about 8 GPa [C-003, C-004, C-005]. The transitions at 4.5 and 8.9 GPa fall in two steps, and the onsets there (6.67, 6.97 K) come from the upper step. The paper's onsets from 4.5 to 7.5 GPa run about 0.4 to 0.6 K below Bi's, and both decrease. The 7.22 K onset at 10.4 GPa, from a single broad transition, lies between Bi's two values there (about 6.5 and 8.2 K) [C-003].

This is a candidate explanation, not a demonstrated one. It cannot account for the onsets near 5 K at 1.1 and 2.5 GPa, and the large critical fields at 1.1 and 7.5 GPa (9.2 and 7.9 T, against about 4 T for Bi-III) argue that the main transition is not Bi, so that it moves with pressure stands (B-01). No Bi data above 10.5 GPa were compared. Susceptibility under pressure on polished crystals, and an XRD search for Bi, would settle it.

![Tc against pressure under four criteria, and the onsets beside elemental Bi](figures/tc_criteria.png)

*Left: the two maxima shrink as the criterion moves from onset to zero resistance. Right: the paper's onsets beside elemental Bi. Redrawn from Figs. 1a, 1b and 7 of Wang et al., arXiv:2608.02394v1 (curve data extracted from the figure); Bi points read from Fig. 6 of Li et al., arXiv:1610.06062.*

#### I-3: The double dome depends on the Tc criterion (B-05)

In Fig. 7 the onset dips 0.8 K between its maxima, while the zero-resistance values are a plateau of 4.6 to 4.8 K from 5.6 to 10.4 GPa. From the figure's curves, the dip is 0.32 K at 50 % resistance, 0.2 K at 10 % and absent at 1 %, against transition widths of 0.7 to 1.9 K. The maxima at 50 % (5.6 and 10.4 GPa) do survive, weakly. No criterion or error bar is given and the repeat run was not available. The established statement is a two-peaked onset over one broad dome with weak structure. Two runs with error bars and a magnetic Tc would decide it.

#### I-4: The second dome is not shown to start with the structural transition, and the new phase is identified from limited evidence (E-02, C-02)

The onset has already risen to 6.97 K at 8.9 GPa, where XRD shows only P-3m1; new peaks are first seen at 10.9 GPa (none at 10.2), a bracket that contains the 10.4 GPa maximum but lies above the start of the rise. XRD is at room temperature on powder in another cell, and no pressure uncertainty or medium for transport is given, so the roughly 2 GPa offset is neither explained nor shown to be real. Pnma rests on one displayed two-phase fit without structural parameters, supported by calculation. Low-temperature XRD with a common pressure scale and a parameter table would resolve it.

## 4. Minor and cosmetic points

- The stated equation-of-state parameters do not reproduce Fig. 2c with B0′ = 4: they give about 16 GPa at the 10.2 GPa volume. B0′ ≈ −1 (P-3m1) or 1.2 (Pnma) would be needed and is not reported (C-04).
- Hc2 curvature shows neither surface nor bulk character (B-09, B-11); Hc2(0) values are extrapolations without uncertainty, and 9.24 T exceeds the weak-coupling Pauli estimate of about 8.1 T without comment (B-10).
- Linear ρH does not show a single band (D-02); calculated pockets are not computed where the Hall sign changes (D-04, D-05).
- No phonon spectrum between 0 and 20 GPa is shown, so stability just above 10 GPa is not (C-06).
- "Exotic" or "unconventional" superconductivity is not probed (E-03).
- Figures S1 and S2 were not available (B-06, B-07).
- Pressure medium, Tc criteria and number of runs are not stated; no data statement.
- The 1.1 GPa normal-state resistivity is about ten times the ambient value of [21] (C-001), without comment.

## 6. References

[21] supports the ambient-pressure statement (read as preprint). [20] supports the ARPES statement. [30] supports the fit form only. The paper does not cite work on pressure-induced superconductivity of Bi.

## 7. Methods

Sound: a dense pressure series to 33 GPa, Hall data at 14 pressures, a diffraction series with a clear transition, and a structure search with stability checks. Gaps: phase purity, Tc criteria, pressure conditions, bulk probe, structural parameters, B0′, uncertainties, data availability.

## 8. What would settle the open questions

1. AC susceptibility or Meissner signal under pressure on polished, Bi-free crystals (smallest set for I-2).
2. Hall, Tc and calculations on a common fine grid from 1 to 5 GPa (I-1).
3. Two runs with stated criteria and error bars (I-3).
4. Low-temperature XRD with refined Pnma parameters (I-4).
5. B0′ and fit inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: pressure modulates superconductivity of BaMg2Bi2 | established |
| B-02: onset maximum 6.67 K at 4.5 GPa | established in part |
| B-04: re-rise to 7.22 K at 10.4 GPa | established in part |
| B-05: double-dome superconductivity | established in part |
| C-01: structural transition near 10.9 GPa | established |
| C-02: new phase is Pnma | established in part |
| E-01: first dome tied to Lifshitz transition | not established |
| E-02: second dome concurrent with structural transition | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ambient surface SC | 1 | Supported | none | High |
| A-02 | ARPES Dirac states | 1 | Supported | none | High |
| B-01 | pressure modulates SC | 2 | Supported | none | Medium |
| B-02 | 6.67 K onset at 4.5 GPa | 2 | Partially Supported | Major | Medium |
| B-03 | zero-R maximum 4.77 K | 1 | Supported | none | Medium |
| B-04 | re-rise to 7.22 K | 2 | Partially Supported | Major | Medium |
| B-05 | double dome | 2 | Partially Supported | Major | Medium |
| B-06 | semiconducting-like (S1) | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | Run 2 (S2) | 1 | Cannot Evaluate | Minor | High |
| B-08 | field suppresses Tc | 1 | Supported | none | High |
| B-09 | surface SC at 1.1 GPa | 2 | Unsupported | Minor | Medium |
| B-10 | Hc2(0) values | 1 | Partially Supported | Minor | High |
| B-11 | surface to bulk | 2 | Unsupported | Minor | High |
| C-01 | new XRD peaks | 2 | Supported | none | High |
| C-02 | Pnma | 2 | Partially Supported | Major | Medium |
| C-03 | 10 % volume step | 1 | Supported | none | High |
| C-04 | EoS parameters | 1 | Unsupported | Minor | High |
| C-05 | Pnma enthalpy | 2 | Supported | none | Medium |
| C-06 | phonon stability | 1 | Partially Supported | Minor | High |
| C-07 | no transition in dome 1 | 1 | Supported | none | Medium |
| D-01 | Hall sign change | 1 | Supported | none | High |
| D-02 | single band | 1 | Partially Supported | Minor | High |
| D-03 | Bi p states | 1 | Supported | none | Medium |
| D-04 | pockets match Hall | 2 | Partially Supported | Minor | Medium |
| D-05 | Lifshitz in calculation | 2 | Partially Supported | Minor | Medium |
| D-06 | Pnma pockets | 1 | Supported | none | Low |
| E-01 | dome 1 and Lifshitz | 3 | Unsupported | Critical | Medium |
| E-02 | dome 2 and structure | 2 | Partially Supported | Major | Medium |
| E-03 | exotic SC | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Adv. Funct. Mater. 32, 2208616 (arXiv:2206.03405v1) | full_text | confirmed |
| C-002 | Takane et al., Sci. Rep. 11, 21937 | full_text | confirmed |
| C-003 | Li et al., arXiv:1610.06062 | full_text | confirmed |
| C-004 | Khasanov et al., arXiv:1802.07139 (Bi-III) | full_text | confirmed |
| C-005 | Khasanov et al., arXiv:1902.09409 (Bi-II) | full_text | confirmed |
| C-006 | Müller et al., J. Alloys Compd. 322, L10 (arXiv:cond-mat/0102517) | full_text | confirmed |
| C-007 | Crossref record of the published version | abstract | confirmed |
| C-008 | Toby, Powder Diffraction 21, 67 (2006) | full_text | confirmed |

## Appendix C: Limits of this review

- The published version and its supporting information were not read (publisher refused); Figures S1 and S2 are unseen.
- Refs. [21], [30] and the Bi sources were read as preprints.
- Refs. [1]–[14], [17]–[19], [23]–[29] were not checked.
- Tc values under other criteria and V(P) points come from the figures, not from data files.
- Elemental Bi was compared only up to 10.5 GPa.
- No raw data are available.
