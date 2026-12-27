# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used by the paper: phase-contrast microscopy (PCM); reflection synchrotron X-ray topography (XRT, calibration, taken from Ref. 20); KOH+NaOH defect-selective etching; FIB sample preparation; weak-beam dark-field TEM; LACBED; a photoelastic/impermeability-tensor model with a continuum-elasticity strain estimate. Ad hoc items were written for PCM, XRT calibration, LACBED/WBDF, the photoelastic model and the inclination confound. No user concerns (standard review).

### Core cards (all apply; none dropped)

| Item | Question (short) | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement p. 13 |
| P-2 | Is the analysis described precisely enough to repeat (profile extraction, image adjustment)? | C-AVAILABILITY 2 | p. 4; Figs. 1b, 2b |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | inclination angles (p. 6), Δn, φ (Supp.) |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | inclinations, Δn_eff, φ |
| P-5 | Is calibration described: the XRT-derived b, the microscope, orientation registration? | C-UNCERTAINTY 3 | pp. 4–6; Fig. 4d |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | tests of rule on dislocations of other types; TSDs |
| P-7 | Were predictions fixed before the check (blinding, pre-assignment)? | C-CONTROLS 2 | HVPE prediction then TEM, p. 7–8 |
| P-8 | Is each ordinary alternative tested by a measurement and not only argued? | C-CONTROLS 3 | b vs inclination; strain component; absorption |
| P-9 | Is each processing step between raw data and figure described? | C-PROCESSING 1 | "brightness and contrast", p. 4 |
| P-10 | Is unprocessed data shown or available for the key results? | C-PROCESSING 2 | Figs. 1b, 2b |
| P-11 | Do the features survive reasonable changes in processing? | C-PROCESSING 3 | dipole direction in noisy panels (b4–b6) |
| P-12 | Is the evidence for tier-3 claims stronger than for routine claims? | C-EVIDENCE 1 | no tier-3 claim identified |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | XRT, TEM/LACBED, PCM |
| P-14 | Does each conclusion in the abstract and conclusion correspond to a result in the body at the same strength? | C-EVIDENCE 3 | Abstract; p. 11 |
| P-15 | Does any value lie beyond established limits? | C-EVIDENCE 4 | phase 7.6 × 10⁻³ rad; Δn 1.1 × 10⁻⁵ |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | 3 × 10⁶ vs 7 × 10⁵ cm⁻²; 1.3° vs Ref. 20; g = 11̄20 vs 1̄1̄20 |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | XRT angles; inclinations; LACBED n; φ |
| P-18 | Do figures show what the text says, with axes, units, scale bars? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY 4 | Fig. 2(a) vs Fig. 3(a) (stated reproduction); Fig. 1b DB/ID |
| P-20 | Is the number of independent units stated per result? | C-STATISTICS 1 | counts per type; one TEM dislocation |
| P-21 | Are effect sizes and uncertainties given? | C-STATISTICS 2 | contrast direction angles |
| P-22 | Are selection, exclusion and comparison choices disclosed? | C-STATISTICS 3 | "representative"; "at least six types" |
| P-23 | Is scatter in keeping with the measurement? | C-STATISTICS 4 | profiles Figs. 1b, 2b |

### Ad hoc items

| Item | Technique | Question | Benchmark | Applies at |
|---|---|---|---|---|
| P-24 | PCM | Is the contrast polarity tied to the phase-plate type, and are the unadjusted contrast and the focal/depth dependence shown? Is the depth integration (43 µm) used as it was derived? | Ref. 24 (opened, arXiv:2511.08989) | pp. 4, 9 |
| P-25 | XRT calibration | Are the XRT images, the contrast rule and the line sense ξ that defines the sign of b shown or cited, and is b assigned per dislocation and not per bundle? | Ref. 20 (opened, arXiv:2606.27744) | pp. 4–5 |
| P-26 | LACBED / WBDF | Are node counts given for at least two non-collinear g, is the sign convention for n and the line sense stated, and is the diffraction pattern registered to the optical image? | Cherns and Preston, J. Electron Microsc. Tech. 13, 111 (1989) (abstract opened in Phase 7: LACBED gives the magnitude and sign of b) and Cherns and Morniroli, Ultramicroscopy 53, 167 (1994) (record only): the specific requirements in the question are the reviewer's judgement (unverified) | p. 8; Fig. 4 |
| P-27 | Photoelastic model | Are the sign and magnitude of the index change tested against the observed polarity, magnitude and profile, and are alternative strain/absorption contributions separated? | Davydov and Tikhonov, Semiconductors 31, 698 (1997): abstract opened; Ref. 24 for depth | pp. 9–10; Supp. |
| P-28 | Confound control | Is the dislocation-line direction measured independently of the contrast pattern for the dislocations used to establish the rule? | Ref. 20; Kokubo et al., Jpn. J. Appl. Phys. 60, SAAD03 (abstract opened) | pp. 6–7 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` (Crossref and arXiv records) on all references that have a DOI or arXiv identifier; DOIs were found by bibliographic search and each was matched to authors, year and title by the script. The paper gives no DOIs.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 20 Ishikawa et al., arXiv:2606.27744 (published as Appl. Phys. Lett. 129, 161903, 2026) | Basis of method: XRT Burgers vectors b1–b6, TED inclination 3.3°, c-axis tilt, honeycomb defect | pp. 4–6 (same sample) | matches (the paper gives no year or title) | none found | high |
| 24 Ishikawa et al., APEX 19, 041003 (2026) | Basis of method: point vs line contrast with inclination, 43 µm depth, TED/TMD contrast, same HVPE wafer | pp. 2, 3, 6, 7, 9 | matches | none found | high |
| 32–35 Kokubo et al. (Raman, GaN) | Comparison: same polarity relation in Raman; basis of the common-strain argument | p. 8, Eq. (1) | match | none found | high |
| Supp. [Davydov and Tikhonov, Semiconductors 31, 698 (1997)] | Source of p11, p12 (key numbers) | Supp. p. 17 | matches | none found | high |
| 31 Kirste et al., Materials 15, 6996 (2022) | Honeycomb defects are TED bundles | pp. 4–5 | matches | none found | medium |
| 36 Anderson, Hirth, Lothe (book); 37 Gmeinwieser and Schwarz, PRB 75, 245213 | εzz ≈ 0 for a straight edge dislocation | p. 9 | 37 matches; 36 is a book, not checked | none found | medium |
| 26–30 LACBED method (Tanaka; Cherns; Morniroli) | Basis of method: g·b = n | pp. 4, 8 | 28, 29 match; 26, 27, 30 not found on Crossref (old or book) | none found | medium |
| 21, 22, 23 Hattori; Hattori; Ishikawa | Prior PCM work; novelty statement | pp. 2–3 | match | none found | medium |
| 25 Kirste et al., Materials 14, 5472 (2021) | Source of the ammonothermal wafer type | p. 3 | matches | a correction exists (Materials 14, 6969; the notice is a one-line stub, content not opened) | low |

Background references checked and found to match: 1–19 and the remaining PCM/polarized-light refs (Refs. 11–19 concern polarized-light and birefringence imaging, mostly in SiC, with Ref. 13 in GaN). Mismatches: Ref. 19 is given as vol. 640 but the record says vol. 650 (cosmetic). Ref. 3 matched only after correcting my first query (the paper's reference is right). No background reference was found with a notice.

**Incomplete or placeholder citations in the text:** Ref. 20 has no title or year and cites the arXiv version of an article that is now published. Ref. 28 ends with a stray "20)". Ref. 23 uses a full-width comma. The Davydov and Tikhonov source appears only in the Supplement.

**Relevant work not cited:**
- Ref. 21 (Hattori et al., APEX 11, 075501) and Ref. 22 (Hattori et al., Solid State Phenom. 376, 47) are cited, but their reported discrimination of threading screw and edge dislocations in SiC by phase-contrast (abstracts opened) is at odds with the statement that "no method for dislocation classification has been reported"; this is a point about how the paper uses them, not about a missing citation.
- Gmeinwieser and Schwarz (Ref. 37) report (abstract only) long linear lineups of edge dislocations in GaN, and a calculated binding energy against glide within a lineup of edge dislocations of parallel Burgers vector orientation; the paper cites it only for εzz and does not use it in the discussion of arrays on p. 8.

## Reading list for Phase 4

Refs. 20, 24, 33 (with 32, 34, 35), the Davydov and Tikhonov source, 31, 37, and 21/22 (for the novelty statement).
