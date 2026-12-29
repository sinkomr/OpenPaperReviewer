# Review of "Local Suppression of Superconductivity in Niobium Films by Focused Silicon Ion Implantation"

| | |
|---|---|
| Paper | arXiv:2610.15200v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper writes focused Si-ion lines across Nb electrodes and shows that each implanted line has a lower transition temperature than the film around it, falling as fluence rises. That core result is clear in the R(T) data. The quantitative and design conclusions are weaker than written. No moat or trapped flux was measured. The "two orders of magnitude" fall in J_C is referred to an unmeasured film value. The I_C R law uses transition temperatures taken from current data, up to 1 K below the R(T) values; applying it with R(T) values, as the paper recommends, overpredicts I_C about threefold or more near T_C on the lines tried here. Several numbers in the text, including the fit constants, disagree with the paper's figures.

**In plain language.** A narrow beam of silicon ions can weaken superconductivity in a chosen strip of niobium, and the data show this well. Whether such strips can trap stray magnetic flux in real circuits has not been tested. The suggested recipe is a starting guess rather than a demonstrated design.

## 2. What the paper establishes

- Implanted lines show a second, lower transition that moves down with fluence while the film stays near 9 K (B-01, B-02, B-03).
- The measured J_C of the lines is of order 0.1–1 MA/cm² below their Tc and decreases toward it (C-02, C-08).
- The geometric cancellation I_C R = J_C ρ l is correct for a uniform line (D-05), and the plotted Exp. 1 data, left out of the fit, mostly agree with the Exp. 2 law (90 % within a factor of 1.9), though not with the 0.75 offset stated (D-04).
- A 2D Ginzburg-Landau model with a weakened disc can hold a vortex (E-01), and the line-to-area fluence conversion is arithmetically right as an estimate (E-05).
- Done well: a complete write-parameter table that recomputes, stated I_C, Tc and R definitions, an unimplanted R(T) reference, disclosure of the excluded 250 nm electrodes, and open statements that flux trapping and the broad-beam conversion are untested.

## 3. Main problems

### 3.1 Critical

No Critical finding: each headline claim survives in some narrower form.

### 3.2 Major

#### I-1: No moat was made or tested (A-01)

The data show local suppression, not a moat: nothing was field-cooled or imaged. The lines are also etched, by 8 to 87 nm (Fig. 2), so "without etching" holds only in the sense that no lithographic etch is used. A field-cooled comparison of implanted, etched and no-moat structures would resolve it.

#### I-2: The J_C reduction factor has no measured reference (C-01)

About 30 MA/cm² is taken for unimplanted Nb. The preprint of [27] reports that value for etched stud-vias, not as a wire design value [C-002], and the preprint of [18] gives none [C-003]. The paper also says electrodes switched before the line below about 5.5 K for the lightest implant (Sec. 3.4), so the film's own switching current on these chips is in doubt. An unimplanted electrode measured at 4.2 K would settle it.

#### I-3: The scaling law and its proposed use (D-01, D-02, D-03)

Fig. 7 shows a real common trend. But the T_C values are not the R(T) ones. Point positions in the vector figure, matched to the temperatures of Fig. 5, give 6.34–6.39 K and 4.67 K for two 100 nm lines, against 7.4 and 5.5 K from R(T) (Fig. 4c). Supercurrent is shown at 6.5 and 5.0 K, above these, so they cannot be the bracket midpoints the paper describes (Sec. 3.6), and those points are absent from the plot. Exp. 1 uses the linear zero of J_C(T). Much of the collapse may therefore come from the data being scaled. The 200 nm Exp. 2 points in the fit are not plotted.

The paper then says one R(T) sweep gives T_C and R. For the 750 nm, 5e12 line, T_C = 5.3 K and R ≈ 2.1 Ω (Fig. 4b) give I_C ≈ 320 µA at 4.2 K from Eq. (1), against 120 µA measured: a factor 2.7, and 3.3–3.5 at 4.3 and 4.7 K. From 2.8 to 3.9 K the same prediction is within 0.7–1.8. A 100 nm line is overpredicted 2.6 times at 4.0 K and about 7 times at 4.5 K. These are two lines, read from plots. The claim that stands is an estimate to about a factor of 2 (1σ), within T/T_C 0.5–0.98, with the paper's I-V-derived inputs. A table of T_C, R and I_C per point and a refit with R(T) values would resolve it.

The drawn line is also not the stated fit (D-08, Sec. 4):

![Fig. 7 with Eq. (1) at the stated constants overlaid](figures/fig7_eq1_overlay.png)

*What to look at: the red dashed curve, Eq. (1) with V0 = 6.0 mV and n = 1.39, against the black line the figure labels as that fit. From Fig. 7 of Qu et al., arXiv:2610.15200v1; cropped, caption removed, red dashed curve added by this review.*

#### I-4: The recommended implant is not shown to work at 4.2 K (E-04)

J_C of the 4.5e17 line was measured only from 5.5 to 6.5 K, and no flux was measured. The recommendation does not mention the missing 4.2 K value. The quoted 5e17 /cm² is a beam-spot figure for a focused line. Used as an areal dose over a 2D moat it would remove about 120 nm at the static sputter yield (about 30 nm at the paper's steady-state net yield), in a 100 nm film; the areal figure the paper gives is 1e17 /cm². A narrower statement stands: 5e11 /cm at 70 keV is a low-damage starting point for focused lines.

## 4. Minor and cosmetic points

- A-02: not every line has Tc, R and J_C.
- A-04: l = 53 nm equates two different widths.
- A-05, A-06: in Fig. 2b the two experiments give two curves that cross and differ by up to about 50 %. The beam (6–11 nm) is much narrower than the cascade and trench (about 50 nm), so depth is not shown to be set by area fluence in the beam spot.
- A-07: with the measured half-depth width, the sputter discrepancy is about 5×, not under 3×.
- A-08: the silicon-rich-surface explanation is untested.
- A-09: the damage-depth sum leaves about 76 nm unaccounted for at the lowest Exp. 1 fluence.
- B-04: a thin proximitized undamaged layer is not excluded.
- B-05: the plateau rises about 4×, not an order of magnitude (Fig. 4c).
- B-06: the 1e11 curve has a shoulder near 8.7 K.
- B-07: 50 nm film results are stated without data.
- B-08: ρ_eff carries unstated uncertainties from l and thickness.
- B-10: implanted Si is not dilute; composition unmeasured (the paper notes this).
- B-11: the cause of the mode difference cannot be assigned from Fig. 2b.
- C-03: the 30 MA/cm² value is not a design value in the sources read.
- C-04: the text gives 0.25–0.33 MA/cm² at 4.2 K for three unidentified electrodes; Fig. 5c shows about 0.24 for one electrode and 0.12 for another.
- C-05: electrode spread is 2–4× in places, not 30 %, and no 30 % margin appears in Sec. 3.6.
- C-06: the 2 K ratio also relies on the assumed film J_C.
- C-07: true only of the 100 nm film.
- D-04: the plotted Exp. 1 points average 0.96 times Eq. (1) (geometric mean 0.88), not 0.75.
- D-06: 1.8 is the spread across all four fluences; lowest to highest is 1.45.
- D-07: the exponent does not identify depairing.
- D-08: the line drawn in Fig. 7 has V0 ≈ 9.1 mV and n ≈ 1.62, not 6.0 mV and 1.39, and the gray band is about 1.35 either way, not 1.9. The two curves differ by less than 1.4× over T/T_C 0.3–0.9.
- E-02: the simulation is not of the written geometry.
- E-03: the 8 nm depth is from the 200 nm chip.
- E-06: the abstract of [29] states 100 keV N2+ ions implanted near 5 K [C-001], about 50 keV per N atom. The paper simulated 100 keV N, so the 2.2 vacancy ratio needs recomputing. At the quoted fluences the Tc values are 3 K (N) and 7.4 K (Si). The broad-beam figure is stated as untested and does not rest on this.
- E-07: "upper bound" is argued only qualitatively.
- E-08: the reason given for needing higher energy conflicts with Sec. 3.3.
- Figure captions: Figs. 5 and 7 colours do not follow Fig. 4's scale (methods Topic 4).

## 6. References

[29] supports the Tc values but not the stated energy (abstract only). [27], read as a preprint, supports a measured stud-via value of 30 MA/cm², not a design value. The preprint of [18] does not contain it (published version not opened). [25], read as a preprint, supports the resistivity comparison. [26] (0.28 K for Si-rich Nb-Si) was not opened and is unverified [C-006].

## 7. Methods

Write parameters and measurement definitions are clearly given. The gaps are: no cross-section or composition data; no unimplanted J_C; three Tc and two R definitions with the fit's Tc not independent of I_C; text values and fit constants that disagree with figures; an under-specified TDGL model; no uncertainties on most derived numbers; and no data statement.

## 8. What would settle the open questions

There are no Critical findings. In order of weight:

1. Field-cool and image implanted, etched and unmoated structures (I-1, I-4).
2. Measure unimplanted electrodes at 2 and 4.2 K (I-2).
3. Tabulate Tc, R and I_C for every fitted point, refit with R(T) values, plot all points, correct the stated constants or the figure, and test on new lines (I-3).
4. Measure J_C at 4.2 K at and around the recommended fluence (I-4).
5. Cross-section microscopy with composition mapping.
6. Rerun SRIM at 50 keV per N.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: implantation as moats without etching | established in part |
| B-01: line Tc falls, film unchanged | established |
| C-01: J_C falls about two orders of magnitude | established in part |
| D-01: single I_C R power law | established in part |
| D-02: estimate of I_C from Tc and R | established in part |
| E-01: model shows vortex capture | established |
| E-04: starting energy and fluence | established in part |
| E-05: broad-beam equivalent (estimate) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Moats without etching | 2 | Partially Supported | Major | High |
| A-02 | What was measured | 1 | Partially Supported | Minor | High |
| A-03 | SRIM range | 1 | Supported | none | Medium |
| A-04 | Lateral extent l | 2 | Partially Supported | Minor | Medium |
| A-05 | Collapse on area fluence | 2 | Contradicted | Minor | High |
| A-06 | Depth set by area fluence | 2 | Unsupported | Minor | Medium |
| A-07 | Sputter estimate | 2 | Partially Supported | Minor | High |
| A-08 | Cause of the shortfall | 2 | Unsupported | Minor | Medium |
| A-09 | Damage depth | 2 | Partially Supported | Minor | Medium |
| B-01 | Tc falls, film unchanged | 1 | Supported | none | High |
| B-02 | Plateau assignment | 1 | Supported | none | High |
| B-03 | Exp. 1 line Tc values | 1 | Supported | none | Medium |
| B-04 | No undamaged layer | 2 | Partially Supported | Minor | Medium |
| B-05 | Tenfold plateau rise | 1 | Contradicted | Minor | High |
| B-06 | No transition at 1e11 | 1 | Partially Supported | Minor | Medium |
| B-07 | 50 nm film | 2 | Cannot Evaluate | Minor | High |
| B-08 | Effective resistivity | 2 | Partially Supported | Minor | Medium |
| B-09 | Comparison with irradiated Nb | 1 | Supported | none | Medium |
| B-10 | Disorder, not alloy | 2 | Unsupported | Minor | Low |
| B-11 | Mode difference not from removal | 2 | Unsupported | Minor | Medium |
| C-01 | Two orders of magnitude | 2 | Partially Supported | Major | Medium |
| C-02 | J_C of the 2 K example | 1 | Supported | none | High |
| C-03 | Design J_C of Nb | 1 | Partially Supported | Minor | Medium |
| C-04 | 4.2 K values at 1e12 | 2 | Partially Supported | Minor | Medium |
| C-05 | 30 % spread | 2 | Contradicted | Minor | High |
| C-06 | 2 K comparison | 2 | Partially Supported | Minor | Medium |
| C-07 | Where supercurrent vanishes | 2 | Partially Supported | Minor | High |
| C-08 | Electrode switches first | 1 | Supported | none | High |
| D-01 | One power law | 2 | Partially Supported | Major | Medium |
| D-02 | Estimate at any temperature | 2 | Partially Supported | Major | Medium |
| D-03 | One R(T) sweep suffices | 2 | Unsupported | Major | Medium |
| D-04 | Exp. 1 against the fit | 2 | Contradicted | Minor | Medium |
| D-05 | Geometry cancels | 1 | Supported | none | High |
| D-06 | Variation of the material factor | 2 | Partially Supported | Minor | High |
| D-07 | Exponent and depairing | 2 | Unsupported | Minor | Medium |
| D-08 | Fit constants 6.0 mV and 1.39 | 2 | Contradicted | Minor | High |
| E-00 | Flux trapping background | 1 | Supported | none | Medium |
| E-01 | TDGL trapping | 1 | Supported | none | Medium |
| E-02 | Written region traps | 2 | Partially Supported | Minor | High |
| E-03 | Lowest useful implant | 2 | Partially Supported | Minor | High |
| E-04 | Recommended implant | 2 | Partially Supported | Major | Medium |
| E-05 | Broad-beam equivalent | 2 | Supported | none | Medium |
| E-06 | Nitrogen comparison | 2 | Partially Supported | Minor | Medium |
| E-07 | Upper bound | 2 | Unsupported | Minor | Low |
| E-08 | 200 nm needs more energy | 2 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [29] Johnson and Moulton 1990 | abstract | confirmed |
| C-002 | [27] Tolpygo et al. 2014 (preprint) | full_text | confirmed |
| C-003 | [18] Tolpygo et al. 2015 (preprint) | full_text | unverified |
| C-004 | [25] Kohopää et al. 2024 (preprint) | full_text | confirmed |
| C-005 | [8] Kapur et al. (preprint) | full_text | confirmed |
| C-006 | [26] Bishop et al. 1985 | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were read by eye from 300–600 dpi crops (about ±10 % on logarithmic J_C, ±0.5 Ω on plateaus). No raw data exist publicly.
- SRIM and TDGL were not rerun.
- The Tc values and fit constants of Fig. 7 were read from the vector drawing (positions to about 0.5 %); matching them to Fig. 5 temperatures is this review's inference.
- [29] was read as an abstract only; [18], [25], [27] as preprints; [26], [28] and the other background references were not opened.
- No supplementary material exists for this paper as far as the arXiv listing shows.
