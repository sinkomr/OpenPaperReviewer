# Phase 1: Checklist and reference triage

## Part A: Checklist

Technique cards selected: no technique cards installed (ablation). Techniques used in the paper, all without a card: pulsed laser deposition of YBCO films; X-ray diffraction and cross-sectional STEM; four-point resistive transport in a PPMS; continuous-wave visible laser illumination of a sample in a cryostat; Tc extraction from R-T curves (onset, half-Rn, zero); current-voltage characteristics near Tc; magnetoresistance at 9 T. No user concerns (standard review).

Core cards used: all seven (availability, uncertainty, controls, processing, evidence, consistency, statistics). Core-card source details are in the card files in `references/checklists/core/` (card items cited by card id below).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the place and form stated? | core/availability.md item 1 | Data availability statement (p.12) |
| P-2 | Is the analysis described precisely enough to repeat (Tc extraction, Rn definition, laser calibration)? | core/availability.md item 2 | Methods paragraph; Figs. 1g, 2, S2 |
| P-3 | Does each reported quantity (Tc values, Rn, lattice parameters, power densities) carry an uncertainty, and how was it obtained? | core/uncertainty.md item 1 | Figs. 1-5; text values |
| P-4 | Are uncertainties carried into derived quantities (c-axis fraction 99.95%, strain inference, penetration fraction)? | core/uncertainty.md item 2 | p.3, p.9 |
| P-5 | Is calibration of laser power, thermometry and thickness described? | core/uncertainty.md item 3 | Fig. S2, S5; thermocouple remark p.6 |
| P-6 | Is there a control in which the claimed effect should be absent (dark heating control, non-illuminated field control, substrate control)? | core/controls.md item 1 | Figs. 2-4 |
| P-7 | Were ordering, blinding or pre-fixed analysis used (sequence of powers, choice of Tc definition)? | core/controls.md item 2 | Figs. 2g, 3c |
| P-8 | For each headline interpretation, is each ordinary alternative (heating, hot spots, substrate, contacts, thermometer lag) tested by measurement? | core/controls.md item 3 | Discussion p.10-11 |
| P-9 | Is every processing step between raw data and plotted result described (Tc extraction, Rn at 90 K, derivative)? | core/processing.md item 1 | Figs. 1g, 2d, 2g, 4 |
| P-10 | Is unprocessed data shown or available for headline results? | core/processing.md item 2 | Figs. 2e, 3b; data on request only |
| P-11 | Do the features survive reasonable processing choices (Tc definition, derivative smoothing)? | core/processing.md item 3 | Fig. 4 dR/dT; Fig. 2g |
| P-12 | Is evidence strong enough for each tier-3 claim (mechanism, genuine nonequilibrium, key insights)? | core/evidence.md item 1 | Abstract; p.10-11 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | core/evidence.md item 2 | Domes; mechanism |
| P-14 | Does each conclusion correspond to a result stated no more strongly? | core/evidence.md item 3 | Abstract; summary |
| P-15 | Does any value lie beyond an established limit or far beyond others' values? | core/evidence.md item 4 | Tc 86.6 K onset against 92 K optimum; Tc recovery of ~8-10 K |
| P-16 | Does each quantity keep the same value across sections and figures? | core/consistency.md item 1 | Baseline Tc, Rn of same film; text against figures |
| P-17 | Can quoted numbers be recomputed (photon energy, penetration fraction, spot area)? | core/consistency.md item 2 | p.10, p.9 |
| P-18 | Does each figure show what the text says, with labelled axes and units? | core/consistency.md item 3 | Figs. 2g, 5 |
| P-19 | Are separate measurements really separate data? | core/consistency.md item 4 | Figs. 2b/2e, 3b, 4 |
| P-20 | Is the number of independent samples stated for each result? | core/statistics.md item 1 | Whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties? | core/statistics.md item 2 | Dome I (0.4-1 K); wavelength trend (<0.5 K) |
| P-22 | Are analysis choices (which runs shown, Tc definition, exclusions) disclosed? | core/statistics.md item 3 | Fig. 2g (833 mW cm-2 missing); Fig. 5 |
| P-23 | Does scatter match the measurement (curves smooth, plotted lines hand-drawn)? | core/statistics.md item 4 | Fig. 5 |
| P-24 | ad hoc: Is the film temperature under illumination established, and is a bolometric (self-heating or hot-spot) origin of the Tc shifts excluded by a dark thermal control? Benchmark: thin-film self-heating produces hysteretic I-V behaviour [C-003, abstract opened]. | ad hoc | Figs. 2, 3; discussion p.10-11 |
| P-25 | ad hoc: Are persistent or history-dependent photo-effects in YBCO (persistent photoconductivity, relaxation) checked by cycling and by waiting after switching the light off? Benchmark: persistent photoeffects with distinct wavelength dependence and relaxation in oxygen-deficient YBCO [C-002, abstract opened]. | ad hoc | Dome I; run order |
| P-26 | ad hoc: Is the optical absorption and penetration depth at each wavelength, and the absorbed fraction, taken from a source that was checked? Benchmark: C-004 (abstract only; does not settle the question, marked unverified judgement). | ad hoc | Fig. 2b-d; p.9 |

Items dropped: none. Core items that apply with qualification: P-1 to P-23 apply to this empirical transport paper; P-15 is applied with the note that the Tc values are normal rather than extreme.

## Part B: Reference triage

Record check for refs 1-5 and 7-23 was done with `scripts/verify_citations.py` on DOIs found through Crossref (22 records match on first author, year and title where the title was comparable; for refs 2, 12 and 14 Crossref returns titles with markup so the title comparison was by eye and agrees). Ref 6 (Jorgensen et al., Phys. Rev. B 36, 3608 (1987)) was not found in my Crossref search and is marked not checked. No correction, expression of concern or retraction was shown on any record checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 3 Cava 1988 | source of numbers (optimum delta 0.07, Tc suppressed beyond 0.55) | Intro p.2 | matches | none found | medium |
| 7 Hartman 2019 | source of a number and of the central premise (vacancy formation energy 1.35-1.91 eV in the visible range; photon energy matching at 1.38 eV) | Intro p.2; discussion p.10 | matches (article no. 114806) | none found | high |
| 9 Markowitsch 2004 | one of several supports; sole cited prior support for Dome I ("slight increase of Tc with laser power ranging from 1 to 4 mW") | Intro; p.10 | matches | none found | high |
| 10 Federici 1995; 11 Markowitsch 2009 | one of several supports for light-induced oxygen migration and Tc enhancement | Intro p.2 | matches | none found | medium |
| 14 Tolpygo 1996 | support for "oxygen vacancy formation (in the visible laser range)" and for a phonon mode | Intro; p.11 | matches | none found | medium |
| 19 Stockhausen 2012 (with 18 Il'in 2005) | support for hot spots in superconducting wires under light | p.7 | matches | none found | medium |
| 20 Yang 2015 | basis of "low concentration of oxygen defects" inference | p.7 | matches | none found | medium |
| 21 Li 1996 | source of the 70-80 nm penetration depth used in the Fig. 4 argument | p.9 | matches | none found | high |
| 22 Kadin 1990; 23 Walko 1994 | theoretical basis of photon-induced vortex-antivortex pairs for the two-bump explanation | p.9, p.10 | matches | none found | medium |

Background, low priority: refs 1, 2, 4, 5, 8, 12, 13, 15, 16, 17 match; ref 6 not checked.

Incomplete or placeholder citations: none. Typographical: "PDF card PDF card 97-064-7653" (p.3); the 9 T data are cited to "Figs. 4(a) and S6" but Fig. S6 is the I-V classification (Q-8).

Relevant work not cited: El Hage et al., Phys. Rev. Lett. 132, 066001 (2024) [C-002] on persistent photoconductivity and photosuperconductivity in oxygen-deficient YBCO, which reports wavelength and oxygen-content dependences and relaxation that bear directly on Dome I and on wavelength dependence; a reader would expect it in a 2026 paper on visible-light photoresponse of YBCO.
