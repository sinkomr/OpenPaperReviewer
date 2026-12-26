# Review of "Different reconstruction pathways toward superconductivity in TaRhTe4 and TaIrTe4 Weyl semimetals"

| | |
|---|---|
| Paper | arXiv:2609.25899v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pressure-induced superconductivity in the Weyl semimetal TaRhTe4 and contrasts its route there with that of TaIrTe4. The superconductivity itself is well shown: two crystals, resistance drops growing with pressure, field suppression, zero resistance at 63-65 GPa, and a large loss of magnetoresistance and Hall signal on compression. The comparison is weaker, mainly because the structural contrast is much smaller than stated: the 23-27 GPa given for TaIrTe4 is the bracket in which distortion first appears in the cited study, whose lattice keeps changing to about 40 GPa or beyond. The calculations in the abstract cannot be checked because the supplement is a placeholder.

**In plain language.** Squeezing this crystal very hard makes it superconduct at about 2 degrees above absolute zero, and the measurements showing that are convincing. The paper also says the sister compound gets there in a different way. One of the two differences it offers (how the crystal structure changes) is much smaller in the earlier study than the paper says. The other (how an electrical signal called the Hall coefficient changes) does differ, but was measured on one crystal of each.

## 2. What the paper establishes

- Superconductivity in compressed TaRhTe4 with onset Tc up to about 2.6 K (B-01), zero resistance at 63.3 and 65.2 GPa (B-02), field suppression (B-04) and consistent onset values (B-05). No earlier report was found (E-01).
- Metallic behaviour throughout (C-01) and a 5 K resistance maximum near 20 GPa in both crystals (C-04).
- A linear Hall resistance (C-05) whose coefficient falls at every measured pressure to about zero (C-07), and a positive magnetoresistance that drops about tenfold (C-10).
- Smooth, self-consistent lattice data to 20 GPa (A-02).
- The TaIrTe4 Hall coefficient does rise and then reverse, as the paper says (E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The narrower TaIrTe4 structural anomaly (E-03)

The abstract says that in TaIrTe4 "the structural anomaly is confined to a narrower pressure interval", and p. 6 gives 23-27 GPa against 20-40 GPa for TaRhTe4. The cited study [C-001] writes that the distortion "occurs between 23.3 GPa and 26.9 GPa", which is where the first departure from the low-pressure cell is bracketed. Its d-spacing plot labels everything above about 25 GPa as a distorted phase to 66.8 GPa; d(002) rises from about 25 to about 37 GPa, and other reflections change or end near 40-50 GPa. An onset bracket for one compound is being compared with a crossover duration for the other. What remains is weaker: TaIrTe4's distortion starts a few GPa higher than the ~20 GPa given for TaRhTe4, so its interval may be somewhat shorter (a later study the paper cites [C-002] gives 27-40 GPa for the coexisting states). Its d(002) reversal is also sharper than anything in Fig. 3c, which is a difference of shape, not of width.

![TaIrTe4 d-spacings against pressure](figures/cai_fig3d_dspacing.png)

*Look at the top curve, (002): it turns up near 25 GPa and keeps rising to about 37 GPa, past the 23-27 GPa interval. From Fig. 3 of Cai et al., arXiv:1811.00402 (Phys. Rev. B 99, 020503); cropped to the d-spacing panel.*

What would resolve it: the same criterion applied to both compounds, ideally on runs with the same pressure medium.

#### I-2: Onset of lattice distortion at 20 GPa (A-03)

Some d-spacings change slope between 20 and 40 GPa, but no fit shows the low-pressure orthorhombic cell failing above 20 GPa, lattice parameters stop at 20 GPa, and no pressure medium is named, so stress-induced kinks are not excluded [C-006]. Le Bail fits with residuals at every pressure would settle it.

#### I-3: Calculations that cannot be checked (D-01, D-02)

The abstract reports additional electron-like bands at the Fermi level and a rising N(EF). The band structures are in supplementary figures that were not supplied, and no code, functional, spin-orbit treatment or input structure is given. The plotted DOS rises about fivefold to 20 GPa. Posting the supplement would settle it.

#### I-4: The general conclusion about distinct pathways (E-04, E-05)

What stands: in the crystals studied, RH(P) differs, and both compounds superconduct after magnetoresistance has been suppressed. What is not shown: that the difference belongs to the material and not to the crystal or conditions. There is one Hall crystal per compound, from separate studies, and the Hall coefficient is not a measurement of the Fermi surface; the paper itself says (p. 4) that it also reflects mobility. For NbIrTe4, two studies put the onset near 27 GPa and above 39 GPa [C-002, C-004], so a few GPa between 20 and 23.8 carries little weight. "Sufficiently reconstructs" has no measure, and the paper already calls ambient TaRhTe4 multiband.

## 4. Minor and cosmetic points

- B-03: not shown: the curve coloured 19.7 GPa in Fig. 1b has no visible downturn (the first is at 22.3 GPa), although Fig. 4a plots a Tc at 19.7 GPa.
- B-06, B-07: the plotted Hc2 fits are H0(1 - t^2), not the usual GL form (1 - t^2)/(1 + t^2). That form fits the same points with about 3.6 T and 4.6-4.8 T instead of 2.1 and 2.8 T, and coherence lengths near 9.5 and 8.5 nm [C-007].

![Two extrapolations of Hc2](figures/hc2_fit_forms.png)

*Green squares (the paper's dashed curve) lie on the blue parabola, not on the red GL fit; both fit the black data points. Redrawn from values read off the insets of Fig. 1(c,f) of Zhao et al., arXiv:2609.25899.*

- B-08: the 12 nm value for NbIrTe4 could not be checked.
- B-09: null traces are shown for few pressures below 20 GPa.
- C-02: S#1's low-temperature R/R300K does not rise progressively; it falls from about 0.71 to 0.64 between 25 and 35 GPa.
- C-03: the S#2 turnover is from one crystal.
- C-06: cited ambient Hall data could not be checked, and [6] has the opposite sign; [6] also differs from [18] in sign for TaIrTe4, so convention may be the cause.
- C-08 (cosmetic): text gives 0.059 cm3/C; Fig. 4b shows 0.056.
- C-09: at 19 GPa RH is still 63% of its 4.1 GPa value.
- C-11: MR fits are in the missing supplement.
- A-01: ambient XRD is in the missing supplement. A-04: "distorted orthorhombic" is a label, not a structure determination.
- D-03: no computed quantity is compared with RH. D-04: the DOS argument for superconductivity is contingent on D-02.
- E-06: a smooth Tc(P) does not show what structural change causes it.
- Wording: the Fig. 4 caption says "left" twice; "perfector A" should be prefactor.

## 6. References

[18] supports the onset pressure, magnetoresistance and Hall statements but not a structural anomaly confined to 23-27 GPa. [19] supports what it is cited for; its 27-40 GPa coexistence range is above that interval but shorter than TaRhTe4's 20-40 GPa. [6] supports the Weyl identification and reports negative ambient Hall resistivity for both compounds. [9] supports the chiral-anomaly statement; its preprint has no Hall data. [20] could be read only as an abstract, and [23] was not found.

## 7. Methods

Sound: two crystals for the transition, field suppression, Hall and MR changes far above noise, smooth low-pressure diffraction. Gaps: no description of the pressure cell, medium or calibration in the main text; one Hall crystal with no data between 19 and 29 GPa; Hc2 extrapolation form; no diffraction fits above 20 GPa; no computational details; no data statement.

## 8. What would settle the open questions

1. The most decisive for the comparison: one structural criterion applied to both TaRhTe4 and TaIrTe4 d-spacings, with media stated.
2. The supplement, with experimental methods and DFT inputs and band structures.
3. Le Bail fits through 20-40 GPa.
4. A second TaRhTe4 Hall crystal, including ambient pressure and 20-28 GPa.
5. The Hc2 formula and criterion, or data to lower temperature.
6. Expanded low-temperature traces up to 25 GPa.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: first observation of superconductivity in TaRhTe4 | established |
| B-01: emerges near 20 GPa, onset Tc 2.6 K at 65.2 GPa | established |
| B-02: zero resistance above 63 GPa | established |
| A-03: coincides with progressive lattice distortion | established in part |
| C-07: Hall coefficient decreases continuously toward zero | established |
| C-10: strong suppression of positive MR | established |
| D-01: additional electron-like bands cross EF | not established |
| D-02: N(EF) increases on compression | not established |
| E-02: TaIrTe4 Hall coefficient rises then reverses | established |
| E-03: TaIrTe4 structural anomaly confined to a narrower interval | established in part |
| E-04: no unique critical pressure or Fermi-surface reconstruction | established in part |
| E-05: distinct pathways once a multiband metal forms | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ambient XRD of both samples | 1 | Cannot Evaluate | Minor | High |
| A-02 | OR indexing below 20 GPa | 1 | Supported | none | Medium |
| A-03 | progressive distortion at the onset of superconductivity | 2 | Partially Supported | Major | Medium |
| A-04 | distorted structure above 40 GPa | 2 | Partially Supported | Minor | Medium |
| B-01 | transition near 20 GPa, onset Tc about 2.6 K at 65.2 GPa | 2 | Supported | none | High |
| B-02 | zero resistance above 63 GPa | 2 | Supported | none | High |
| B-03 | downturn at 19.7 GPa | 1 | Unsupported | Minor | Medium |
| B-04 | field response confirms superconductivity | 2 | Supported | none | High |
| B-05 | onset values 2.3 and 2.6 K | 1 | Supported | none | High |
| B-06 | Ginzburg-Landau upper critical fields | 2 | Partially Supported | Minor | Medium |
| B-07 | coherence lengths | 1 | Partially Supported | Minor | Medium |
| B-08 | comparison with NbIrTe4 coherence length | 1 | Cannot Evaluate | Minor | Low |
| B-09 | no transition above 1.5 K below 20 GPa | 1 | Partially Supported | Minor | High |
| C-01 | metallic behaviour | 1 | Supported | none | High |
| C-02 | S#1 ratio rises progressively to 44.3 GPa | 1 | Contradicted | Minor | High |
| C-03 | S#2 ratio reverses at 45.6 GPa, about where the transition completes | 1 | Partially Supported | Minor | Medium |
| C-04 | 5 K resistance maximum near Pc1 | 1 | Supported | none | High |
| C-05 | linear Hall resistance | 1 | Supported | none | High |
| C-06 | agreement with earlier ambient Hall data | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | continuous decrease of the Hall coefficient toward zero | 2 | Supported | none | High |
| C-08 | RH of 0.059 cm3/C at 4.1 GPa | 1 | Contradicted | Cosmetic | High |
| C-09 | Hall and MR strongly suppressed approaching Pc1 | 1 | Partially Supported | Minor | High |
| C-10 | strong suppression of positive magnetoresistance | 2 | Supported | none | High |
| C-11 | field exponent of MR | 1 | Cannot Evaluate | Minor | High |
| D-01 | additional electron-like bands cross EF | 2 | Cannot Evaluate | Major | High |
| D-02 | N(EF) increases on compression | 2 | Cannot Evaluate | Major | Medium |
| D-03 | calculations consistent with the Hall suppression | 2 | Unsupported | Minor | High |
| D-04 | increasing N(EF) may favour superconductivity | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | first observation in compressed TaRhTe4 | 2 | Supported | none | Medium |
| E-02 | TaIrTe4 Hall coefficient rises then reverses | 1 | Supported | none | High |
| E-03 | TaIrTe4 structural anomaly confined to a narrower interval | 2 | Partially Supported | Major | Medium |
| E-04 | no unique critical pressure or Fermi-surface reconstruction | 2 | Partially Supported | Major | Medium |
| E-05 | distinct pathways once a multiband metal is formed | 2 | Partially Supported | Major | Medium |
| E-06 | progressive development, not an abrupt transition | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cai et al. 2019, TaIrTe4 | full_text | confirmed |
| C-002 | Long et al. 2021, MIrTe4 | full_text | confirmed |
| C-003 | Shipunov et al. 2021 | full_text | confirmed |
| C-004 | Mu et al. 2021, NbIrTe4 | abstract | confirmed |
| C-005 | Behnami et al. 2025 | full_text | confirmed |
| C-006 | Klotz et al. 2009 | abstract | confirmed |
| C-007 | Werthamer et al. 1966 | abstract | confirmed |
| C-008 | Behnami thesis 2025 | none | unverified |

## Appendix C: Limits of this review

- No supplementary material was available (ambient XRD, RH definition, MR fits, band structures, probably the methods).
- [20] was read only as an abstract; [23] was not found, so C-06 rests partly on unread material.
- [18], [19], [6] and [9] were read as repository or preprint versions; the E-03 finding rests on the accepted manuscript of [18].
- References [1]-[5] and [7]-[17], [21] were checked for their bibliographic record only, not read for content (except the opening of [7] and [8]).
- Values from figures were read from the embedded images; no raw data are available.
