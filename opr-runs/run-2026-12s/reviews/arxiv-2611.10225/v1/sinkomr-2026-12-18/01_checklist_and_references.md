# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: single-crystal growth by chemical vapour transport with composition inherited from a batch; VSM magnetometry; broadband CPW-based field-swept FMR with lock-in (dP/dH) detection; line-shape fitting of single and two features; in-plane Kittel fits of Hr(f); linear fits of linewidth against frequency (Gilbert damping and inhomogeneous broadening); derived anisotropy K_U from 4 pi Ms and 4 pi M_eff. Ad hoc items were written for the FMR analysis, the multi-mode interpretation and the sample characterisation (P-24 to P-30). No items were written for VSM or crystal growth beyond the core cards.

No user concerns (standard review, automated run).

### Core cards (all seven apply)

| # | Question (short) | Source | Applies at |
|---|---|---|---|
| P-1 | Are data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis code available, or is the analysis detailed enough to repeat? | C-AVAILABILITY 2 | Eqs. 2-4, p. 8; p. 11 |
| P-3 | Does every headline quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | abstract values; Figs. 2, 5; K_U |
| P-4 | Are uncertainties propagated into derived quantities (K_U, alpha, g correlation)? | C-UNCERTAINTY 2 | pp. 13-16, Fig. 5(d) |
| P-5 | Is the calibration (field, temperature, power, Ms) described? | C-UNCERTAINTY 3 | pp. 4-5 |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | second mode (Figs. 3-4) |
| P-7 | Were steps taken against expectation (blinding, fixed analysis)? | C-CONTROLS 2 | fitting below T* |
| P-8 | Is each ordinary alternative to the headline interpretation tested by measurement? | C-CONTROLS 3 | p. 10-11 interpretation |
| P-9 | Is each processing step (line-shape fit, background, normalisation, windows) described? | C-PROCESSING 1 | pp. 8, 11, Fig. 3(a) |
| P-10 | Is unprocessed data shown next to processed for key results? | C-PROCESSING 2 | Figs. 3(b), 4(a) |
| P-11 | Do the features survive reasonable changes of processing choices? | C-PROCESSING 3 | two-component fits |
| P-12 | Is evidence in proportion to the claim size (tier 3)? | C-EVIDENCE 1 | no tier-3 claim; applied to the interpretations |
| P-13 | Does more than one independent line of evidence support each headline claim? | C-EVIDENCE 2 | second mode; crossover |
| P-14 | Is each conclusion traceable to a result, stated no more strongly? | C-EVIDENCE 3 | abstract; conclusion |
| P-15 | Is any value beyond an established limit or beyond others' best values accounted for? | C-EVIDENCE 4 | g_eff = 2.45, g = 1.8, alpha = 0.15 |
| P-16 | Same samples and values everywhere (abstract, text, figures, SI)? | C-CONSISTENCY 1 | Oe vs kOe; alpha 0.096 vs 0.091; SI caption |
| P-17 | Can quoted numbers be recomputed from the inputs? | C-CONSISTENCY 2 | Kittel and K_U checks |
| P-18 | Do the figures show what the text says (axes, units, labels)? | C-CONSISTENCY 3 | Figs. 3, 4, S5 |
| P-19 | Are separate measurements really separate data? | C-CONSISTENCY 4 | Fig. 3(a) vs S3; Fig. 4(a) vs 3(b) |
| P-20 | Number of independent samples and what counts as one? | C-STATISTICS 1 | one crystal |
| P-21 | Effect sizes with uncertainties, not thresholds? | C-STATISTICS 2 | T* definition |
| P-22 | Analysis choices disclosed (windows, which spectra shown, T* choice)? | C-STATISTICS 3 | p. 11 |
| P-23 | Does the scatter match the measurement noise? | C-STATISTICS 4 | Fig. 2(d), 5, S4, S5 |

Dropped: none.

### Ad hoc items (technique-specific)

| # | Question | Source | Applies at |
|---|---|---|---|
| P-24 | g_eff and 4 pi M_eff are strongly correlated in an in-plane Kittel fit; are they separated, e.g. by fixing M_eff from magnetometry, by showing the covariance, or by a wide enough frequency range, and is g_eff quoted with that systematic? | ad hoc; benchmark Shaw et al. 2013 (C-004) | pp. 8, 13-14 |
| P-25 | Is the linewidth shown to be linear in f over a range wide enough to separate Gilbert damping from inhomogeneous, two-magnon and mosaic contributions, and is the damping labelled as an upper bound where it can contain them? | ad hoc; benchmark Kalarickal et al. 2006 (unverified judgement: record only) and Alahmed et al. 2021 (C-002) | p. 8, Fig. 2(d), S4 |
| P-26 | Is the magnetisation saturated at the resonance fields used in the Kittel fit, in particular at low f and near TC (an unsaturated or field-dependent M biases g and M_eff)? | ad hoc; benchmark Alahmed et al. 2021 (C-002) | Fig. 2(c), p. 13, Fig. S1(b) |
| P-27 | For multiple resonance lines, are intrinsic modes distinguished from domain modes, sample inhomogeneity, spin-wave (exchange-conductivity or standing) modes and CPW/geometry artefacts, by field-orientation dependence, other samples, thickness or full dispersion of each line? | ad hoc; benchmark Alahmed et al. 2021 (C-002); McMichael et al. 2003 (unverified judgement: record only) | pp. 9-11 |
| P-28 | Is the line-shape model (derivative Lorentzian plus linear background) adequate when Delta H is comparable to Hr, and are residuals shown for the fits that carry a claim? | ad hoc; benchmark Harder et al. 2011 (unverified judgement: record only) | p. 8, Fig. 4(a) |
| P-29 | Are composition, homogeneity and structure of the measured crystal itself established, given that the source work reports stacking disorder for this composition? | ad hoc; benchmark May et al. 2020 (C-001) | p. 5 |
| P-30 | Is the static comparison for "no anomaly" made at fields and temperature protocol comparable to the FMR (saturated state, same crystal), and is "comparably pronounced" given a quantitative bound? | ad hoc; logic only (no benchmark needed) | Figs. 1(b), 4, S1 |

Benchmarks marked "unverified judgement" are records only (the sources were not opened in this run) and stay on the list as unverified judgement.

## Part B: Reference triage

Record check: all 39 records were looked up (Crossref by bibliographic query to find DOIs, then `verify_citations.py` on the 38 that have a modern DOI; [19] Landau-Lifshitz 1935 has no DOI and was not checked). The script reported 38 matches and no mismatch (first author, year and title agree; for refs whose title contains markup it asked for a hand comparison, done: [2], [6], [8], [12], [13], [15], [29], [36], [39] match by hand). No correction, expression of concern or retraction was reported on any record. DOIs were found by this review, not printed in the paper.

### Priority references

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] May et al., PRMaterials 4, 074008 (2020) | sole support for Co site preference, structure, TC enhancement, easy-plane change at x about 0.28, suppressed 120 K anomaly; source of the crystal batch and its composition | pp. 3, 4, 5, 6, 10, 11 | matches | none found | high |
| [8] Alahmed et al., 2D Mater. 8, 045030 (2021) | comparison benchmark for damping in the parent compound | p. 3, p. 15 | matches | none found | high |
| [16] Sampaio et al., Nano Lett. 25, 14341 (2025) | cited for the absence of a static anomaly and for CFGT stabilising an easy-plane state with enhanced TC | p. 3-4 (twice) | matches | none found | high |
| [25] Shaw et al., JAP 114, 243906 (2013) | basis for "typical g about 2.1 for 3d metals" and for g/M_eff correlation | p. 8, 13 | matches | none found | high |
| [29] Jiang et al., PRB 113, 184437 (2026) | cited for the temperature trend of g_eff and for the large departure from g = 2 in a metallic Fe/Co-Te system | p. 13, 14 | matches | none found | high |
| [30] Wu et al., APL 123, 192403 (2023) | comparison benchmark: damping in other vdW magnets | p. 15 | matches | none found | high |
| [39] Ni et al., Adv. Mater. 38, e15150 (2026) | support for "magnetic energy landscape reconstruction" | p. 16 | matches | none found | medium |
| [17] Bera et al., PRB 110, 224401 (2024) | parent-compound room-temperature FMR (g, alpha) not compared with the paper's values | p. 4 | matches | none found | medium |
| [31] Shen et al., JMMM 528, 167772 (2021) | comparison benchmark: damping in CrI3, CrBr3 | p. 15 | matches | none found | medium |
| [22] Kalarickal et al., JAP 99, 093909 (2006) | basis for the linewidth method and the reading of Delta H0 | pp. 8 (three times) | matches | none found | medium |
| [6] May et al., ACS Nano 13, 4436 (2019) | source of TC = 310 K for undoped Fe5GeTe2, of site structure | pp. 3, 6, 8 | matches | none found | medium |
| [18] Tian et al., APL 116, 202402 (2020) | support for TC enhancement by Co | p. 6 | matches | none found | low |
| [33], [34], [35], [32] | permalloy and CoFeB damping values used as benchmarks (0.007-0.013; 0.004-0.015) | p. 15 | matches | none found | low |
| [36], [37] | Cr2Ge2Te6 damping range | p. 15 | matches | none found | low |
| [38] Lawati et al. (2026) | "several inequivalent Fe/Co relaxation channels" support | p. 15 | matches | none found | low |

Background (low priority), records match, no notices: [1]-[5], [7], [9]-[14], [19]-[21], [23], [24], [26]-[28]. [19] (Landau-Lifshitz 1935) was not checked (no DOI).

### Incomplete or placeholder citations

None. Every bracketed number has an entry. Several statements cite a source for a claim the source may not make (Phase 4): the sentence on p. 3-4 "The absence of a corresponding anomaly in static magnetization suggests that the magnetic behavior differs substantially from that of the parent compound [16]"; the sentence "Co-doped in Fe5GeTe2 (CFGT) provides a route to stabilizing an easy-plane ferromagnetic state with an enhanced ordering temperature [16]"; "[29]" at the end of "falls to about 1.8 +- 0.2 at 200 K [Fig. 5(a)] [29]"; "[30] [31]" for damping in other vdW systems. Reference [28] is cited as support for "nonuniform spin-wave modes" in permalloy, a different system.

### Relevant work the paper does not use

- [17] and [8] (both cited by the paper) report room-temperature in-plane FMR of undoped Fe5GeTe2: g = 2.061 and alpha = 0.0603 in [17]; g = 2.05-2.23 and alpha_eff up to 0.032 in [8]. The paper compares its damping with [8] but not its g_eff = 2.45 with either, though these are the closest comparators for a "large g" statement. Both were opened in this run (C-002, C-005).
- No uncited work is named here beyond the above.

## Reading list for Phase 4

[15], [8], [16], [25], [17], [39], [30], [29], [31] (the last three if reachable; otherwise recorded as could not access).
