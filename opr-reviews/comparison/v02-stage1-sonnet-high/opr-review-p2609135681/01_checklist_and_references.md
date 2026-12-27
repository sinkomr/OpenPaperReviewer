# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: reactive IBAS growth; XRD (θ-2θ); cross-section SEM grain-width analysis; four-probe R(T) and R(T,H); Mott/ES/Arrhenius linearisation with extraction of T0; Hc2(T) fitting with BCS/WHH/power-law forms and a coherence-length estimate; Tc-versus-T0 comparison. Ad hoc items were written for IBAS growth, VRH analysis, Hc2 analysis and the Tc-versus-disorder comparison (the techniques the headline rests on). No items were written for XRD or SEM beyond core cards.

No user concerns (standard review, nothing to tag `user`).

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-8 available, and is their location stated? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fit ranges, weights, smoothing, T0 extraction) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 4-8 |
| P-3 | Does each headline quantity (n, Hc2(0), ξ(0), T0, Tc, R□) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Abstract; Figs. 4, 7, 8 |
| P-4 | Are fit uncertainties carried into ξ(0) and T0? | C-UNCERTAINTY 2 | Eq. 4; Fig. 7 |
| P-5 | Are thermometry, XRD alignment/calibration and the profilometer thickness described? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a control comparison for the role of the ion beam, and for nitrogen content versus other growth variables? | C-CONTROLS 1 | Abstract; Sec. III |
| P-7 | Were fit windows, which films to show and which to exclude fixed in advance? (Blinding is not applicable to this kind of measurement.) | C-CONTROLS 2 | Figs. 5-8 |
| P-8 | For each headline interpretation (VRH, grain-boundary scattering, decoupling by column interior, disorder as control parameter) are ordinary alternatives tested by a measurement? | C-CONTROLS 3 | Sec. III, IV |
| P-9 | Is every processing step described: normalisation, smoothing ("ZrN15 data was smoothed"), midpoint criterion, fit range? | C-PROCESSING 1 | Figs. 1, 4, 6 |
| P-10 | Is unprocessed data shown next to processed data for key results? | C-PROCESSING 2 | Figs. 4-6 |
| P-11 | Do the VRH and Hc2 results survive a change of fit window? | C-PROCESSING 3 | Figs. 4, 5, 7 |
| P-12 | For the tier-3 claim (decoupling of localization and superconductivity), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; Fig. 8 |
| P-13 | Does more than one independent measurement support each headline claim (e.g. localization, composition, disorder)? | C-EVIDENCE 2 | whole paper |
| P-14 | Does each abstract and conclusion sentence match a result stated as strongly as the result allows? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Are Tc, Hc2(0), ξ, T0 compared with established limits and with other ZrN films, and differences accounted for? | C-EVIDENCE 4 | Abstract; Sec. III |
| P-16 | Does each quantity have one value everywhere (power density, deposition temperature, fit window, R□ range)? | C-CONSISTENCY 1 | Table I; text; Figs. 5-8 |
| P-17 | Can the quoted numbers be recomputed (ξ from Hc2, ratios, ranges, WHH slope)? | C-CONSISTENCY 2 | Eq. 4; p4-5 |
| P-18 | Do figures show what the text says, with labelled axes and identified samples? | C-CONSISTENCY 3 | Figs. 1-8 |
| P-19 | Are panels presented as different films different data? | C-CONSISTENCY 4 | Figs. 1, 2, 6 |
| P-20 | Is the number of independent films stated for each result, and the unit of replication? | C-STATISTICS 1 | Figs. 3, 7, 8 |
| P-21 | Are conclusions based on effect sizes with uncertainty, not on R² thresholds? | C-STATISTICS 2 | Fig. 4b |
| P-22 | Are exclusions and comparisons disclosed (which films are in Fig. 7 versus Fig. 8)? | C-STATISTICS 3 | Figs. 7, 8 |
| P-23 | Does scatter match the measurement (Fig. 3d widths, Fig. 8 Tc values)? | C-STATISTICS 4 | Figs. 3d, 8 |

All seven core cards apply; none was dropped. C-PROCESSING applies because smoothed, normalised and fitted data are shown.

### Ad hoc items

| Item | Question | Source | Where | Benchmark |
|---|---|---|---|---|
| P-24 | Is T0 large compared with the fit temperatures (hopping exponent (T0/T)^(1/4) of order one or more), and is the localization length implied by T0 and N(EF) physically sensible (smaller than film thickness and grain size)? | ad hoc (VRH) | Figs. 5, 7 | B. I. Shklovskii and A. L. Efros, Electronic Properties of Doped Semiconductors (Springer, 1984): not opened; unverified judgement (C-011) |
| P-25 | Is the choice among T^-1/4, T^-1/2 and 1/T supported over a wide range of temperature and resistance (several-fold change in R), and are other low-T forms for weakly disordered metals (T^1/2, ln T, power law) tested? | ad hoc (VRH) | Fig. 5 | same, unverified judgement (C-011) |
| P-26 | Is the WHH comparison made with the full form (spin and spin-orbit parameters), is the fitted slope at Tc consistent between forms, and are fits extrapolated only where the data constrain them (data down to a fraction of Tc)? | ad hoc (Hc2) | Fig. 4b; Eq. 2 | C-001 (opened: "Nominally this method is well founded in the region close to Tc"); WHH paper (C-012) unverified |
| P-27 | Are the Tc and Hc2 criteria stated, and is the film in the field series identified by R□ and Tc? | ad hoc (Hc2) | Fig. 4 | unverified judgement |
| P-28 | Is the role of the ion beam tested by growing films without the beam under otherwise identical conditions? | ad hoc (IBAS) | Abstract; Intro | C-001 and C-002 (opened) both compare IBAS with conventional sputtering in the same chamber |
| P-29 | Is nitrogen (and oxygen) content measured for the films, so that "nitrogen flow" can be tied to composition and disorder? | ad hoc (IBAS) | Sec. II, III | C-009 (opened abstract) determines composition by XPS as a function of N2 fraction |
| P-30 | Does a Tc-versus-disorder plot include all films, superconducting and not, and is Tc compared with R□ as well as with T0? | ad hoc (Tc vs disorder) | Figs. 1, 7, 8 | C-001 (opened) plots Tc scaled by thickness against sheet resistance for several nitrogen flows |

## Part B: Reference triage

Records were checked by looking each reference up in Crossref (DOIs found by title search; the paper prints none) with `scripts/verify_citations.py`: 34 of the 34 looked up matched on first author, year and title (title comparison by hand for refs. 14, 26, 27). Reference 20 and reference 22 have no separate DOI: ref. 20 is a duplicate of ref. 19 (adds a URL), ref. 22 duplicates ref. 1. Ref. 23's Crossref record carries an erratum notice: Corrigendum, Thin Solid Films 2024 (doi:10.1016/j.tsf.2024.140574); its content was not read.

### References that arguments lean on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 4 (Draher, IBAS TiN) | basis of method (IBAS choice); sole support for the statements that IBAS increases Tc of TiN and enhances texture in TiN | Intro p1; p2 | matches | none found | high |
| 18 (Polakovic, IBAS NbN) | basis of method; sole support for NbN Tc increase and texture | Intro p1; p2; p3 | matches | none found | high |
| 8 (Potjan, 300 mm HfN/ZrN) | comparison/benchmark: "7 nm reported for reactively sputtered ZrN" | p4 | matches | none found | high |
| 26, 27 (WHH) | theoretical basis of the Hc2 analysis | p3-4 | matches (title compared by hand) | none found | high |
| 28 (May, MBE ZrN on GaN), 29 (Chen, ZrNx dome) | one of several supports for "lower deposition temperatures lead to more insulating behavior" | p5 | match | none found | medium |
| 19-22 (ZrNx/TiN/ZrN transport; 20, 22 duplicates) | one of several supports for "established reports of disorder-driven transport evolution" and "reduced crystalline coherence" | p2, p3 | match | none found | medium (19, 21), low (20, 22) |
| 15, 16, 17 | one of several supports for the statement that IBAS enhances densification, adhesion, voids and texture | Intro p1 | match | none found | medium |
| 12, 14 (ZrN4 and Zr3N4 DFT), 11, 13 | one of several supports for "ZrN ... as a dielectric or insulating layer" | Intro p1 | match | none found | medium (12, 14), low (11, 13) |
| 5 (Wallraff 2004), 6 (Baselmans 2007) | one of several supports for TiN attention "due to ... superconducting properties" | Intro p1 | match | none found | medium (5), low (6) |
| 23 (Anders SZD) | basis of microstructure classification | p3 | matches; text says 2009, list says 2010 | erratum 2024 (not read) | medium |

### Background references (low priority)

1, 2, 3, 7, 9, 10, 11, 13, 24 (BCS), 25 (Gorter-Casimir): background or used for the parabolic form; records match, no notices. Background reference 6 has no abstract in the records reached.

### Incomplete or uncited references

- References 30 to 36 (Mei; Roman; Kou; Haberkorn; Guo; Lamni; Lisunov) appear in the list but nowhere in the text (the text cites 1-29). Several concern ZrNx hopping conduction (refs. 32, 33, 34, 36) and are exactly the literature the VRH analysis would be compared with; this suggests a removed passage.
- Reference 1 and 22 are the same work (Pilloud et al.); references 19 and 20 are the same work (Liang and Dai).
- "Anders, 2009" in the text is "Anders, 2010" in reference 23 (the online date is 2009).
- No "[ref]" placeholders.

### Relevant work not cited

- The paper compares its N2-flow tuning to nothing from the same group's IBAS NbN paper beyond a Tc statement; C-002 (opened) states for NbN that IBAS gives "lower sensitivity to nitrogen concentration during deposition", which bears on the claim that nitrogen flow tunes the films, and is not mentioned.
- C-001 (opened) states for TiN with the same ion energy and current (100 eV, 0.5 A) that the beam does not "sufficiently promote any predominant orientation outside of TiN (111)" (the source reads "do no sufficiently promote"); this bears on the stated reason for choosing IBAS (texture) and is not mentioned.

Core-card benchmark sources (JCGM 100, Wilkinson et al., Munafo et al., etc.) are named on the cards but no verdict here relies on them; they were not opened.
