# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: aberration-corrected HRTEM imaging of light atoms; image and wave-propagation simulation; time-series HRTEM of beam-exposed specimens. Ad hoc items were written for these three. No user concerns. Core cards are applied as below; none was dropped as a whole.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are raw images, processing code and analysis inputs available? | C-AVAILABILITY | Data availability, p. 22 |
| P-2 | Do measured distances, widths, contrasts and displacements carry uncertainties with a stated definition and calibration? | C-UNCERTAINTY | Figs. 2, 4, 5, Table 1 |
| P-3 | Is there a null test: the same H-identification procedure on H-free specimens and on simulated noisy images without H? | C-CONTROLS | Figs. 2, 4, 5 |
| P-4 | Are filtering, background subtraction, site selection and exclusion stated? | C-PROCESSING | Methods |
| P-5 | Is the evidence in proportion to claims of a new imaging mechanism and of tunneling? | C-EVIDENCE | pp. 9, 13 |
| P-6 | Do text, figures, captions, table and methods agree? | C-CONSISTENCY | whole paper |
| P-7 | Are sample sizes (images, cells, columns, specimens) and the meaning of histograms and spreads given? | C-STATISTICS | Figs. 1-5, Table 1 |
| P-8 | Is claimed resolution consistent with the information limit of the recorded images, and shown on a structure of known separation? | ad hoc (HRTEM); benchmark: Barthel & Thust 2008 [C-001] | pp. 7, 11 |
| P-9 | Does the simulation compared with experiment include the whole imaging chain (specimen, objective lens, detector, noise) for every element? | ad hoc (simulation); benchmark: Susi et al. is not relevant here; unverified judgement | pp. 9, 20; Figs. 3, S6, S9 |
| P-10 | Is electron knock-on of the lightest atom estimated for the dose used, and is beam damage separated from intrinsic dynamics? | ad hoc (time series); benchmark: Susi, Meyer, Kotakoski [C-006] | p. 13; Fig. 5 |
| P-11 | Is specimen preparation excluded as a source or sink of hydrogen? | ad hoc (specimen); benchmark: Chang et al. 2019 [C-007] | pp. 19-20 |

## Part B: Reference triage

Record check: the list gives no DOIs. High and medium references were looked up by DOI found in this run (OpenAlex, Europe PMC) or by arXiv id; no retraction or correction notice was seen on any of those looked up, but notices were not searched exhaustively.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 19 | Sole support for the "resolution dilemma" premise (dYF poorer than dinfo) | p. 4 | matches | high |
| 25 | Source of the comparison numbers for ptychography (contrast, width) | pp. 7, 15 | matches | high |
| 28 | Theoretical basis for reading Eq. (1) as ballistic amplitude contrast | p. 9 | matches | high |
| 29 | Sole support for the polar phase of H-LaAlO3 after hydrogenation | p. 11 | matches as a record; title is about Pb(Zr,Ti)O3 | high |
| 13 | Source of a "~4% in PdHx" contrast value and "~5 times" comparison | pp. 3, 11 | matches (preprint arXiv:2508.11142 confirms work) | high |
| 34 | Support that contrast is immune to dose rate | p. 16, SI | matches | medium |
| 43 | Given as source of Born charges | p. 21 | entry is Kresse & Furthmüller (VASP): does not fit the use | medium |
| 2 | 14 pm ptychography benchmark | p. 3 | matches | low |
| 10, 11, 33 | STEM thickness limits | Table 1 | not checked | low |
| 24, 30, 31, 41, 50 | DyScO3 FE transition, La M4,5 valence, electrostatic storage, SrCoO2.5 H content, gap | pp. 4, 11, 13, 19-22 | not checked | low |

Background, low priority, not checked (no DOI in the list): 1, 3-9, 12, 14-18, 20-23, 26, 27, 32, 35-40, 42, 44-49.

Citation problems seen in the text:
- DFT and Born-charge citations are offset: ref. 43 (VASP) is cited for Born effective charges, "VASP code 44, 45" cites a VASP paper and Blöchl's PAW paper.
- "Methods" cites ref. 41 (SrCoO2.5) to check an H content in LaAlO3.
- Supplementary ref. 9 (Pb(Zr,Ti)O3 domain walls) is given for diffraction channeling.

Relevant work not cited:
- Meyer, Girit, Crommie, Zettl, Nature 454, 319 (2008), arXiv:0805.3857 [C-005]: conventional TEM detection and tracking of H adatoms on graphene; bears on "capability of resolving hydrogen has not yet been validated".
- Chang et al., Nat. Commun. 10, 942 (2019) [C-007]: room-temperature FIB introduces hydrides in commercially pure Ti.
