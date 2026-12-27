# Checklist and reference triage

## Part A: checklist

Techniques: magnetotransport SdH analysis; angle-dependent SdH; weak localization; universal conductance fluctuations; two-carrier Hall analysis. Ad hoc items written for SdH, WL, UCF and nanowire transport.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is structural quality shown at the scale claimed? | C-EVIDENCE | Fig. 1a |
| P-2 | Is background subtraction described and are features robust to it? | C-PROCESSING | Figs. 2, 3, 4 |
| P-3 | Do derived densities and lengths recompute, with matching dimensionality? | C-CONSISTENCY | SI Eqs. 1, 5 |
| P-4 | Are uncertainties given and adequate? | C-UNCERTAINTY, C-STATISTICS | masses, mobilities, lengths |
| P-5 | Are alternative explanations tested by measurement? | C-CONTROLS | Secs. 3.2, 3.4-3.6 |
| P-6 | Are comparisons made with one variable changed, and replicated? | C-CONTROLS, C-STATISTICS | thinning, wires, Sn content |
| P-7 | Are WL/UCF formulas correct for dimension, temperature and geometry, with all fit parameters? | ad hoc, benchmark C-031, C-029 | SI Eqs. 4, 6, 7 |
| P-8 | Are there enough oscillation periods and consistent phase for an SdH assignment? | ad hoc, benchmark C-027 (angle and frequency analysis), otherwise judgement (unverified) | Figs. 2, 3 |
| P-9 | Is the parallel-conduction argument quantitative? | ad hoc, benchmark C-031, unverified judgement | Sec. 3.4, 3.5 |
| P-10 | Are band-structure inputs sourced for the actual strain and composition? | ad hoc, unverified judgement | Sec. 2 |
| P-11 | Does the wire measurement separate wire from contact resistance? | ad hoc, unverified judgement (standard four-probe practice) | Sec. 3.3 |
| P-12 | Do references support their use, and is data availability stated? | C-AVAILABILITY, C-EVIDENCE | throughout |

No core card was dropped.

## Part B: reference triage

Record check: identifiers from a Crossref title search, then the record lookup script. All numbered references 1-43 correspond to existing records; no correction or retraction was reported by the lookup. Ref 18's title search returns the journal cover entry (10.1002/aelm.202570004); the DOI printed in the paper (10.1002/aelm.202400565) resolves to the article in OpenAlex. Ref 27's search returned a different record; the paper's citation (Phys. Rev. X 5, 031037) was confirmed by its DOI 10.1103/PhysRevX.5.031037. Ref 15 lookup failed (rate limit; background).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 1, 2 | sole support, background | Sec. 1 | matches | low |
| 5 | source of the 80-100 meV | Sec. 2, 3.4 | matches | high |
| 18 | baseline values, fabrication, band data | throughout | matches | high |
| 19 | vacancy argument | Sec. 2, 3.4 | matches | high |
| 24 | HLN formula | Sec. 3 | matches | medium |
| 25, 26, 27 | basis of dimensionality inference | Sec. 3.2 | matches | high |
| 28, 29 | UCF mechanism and formula | Sec. 3.4-3.6 | matches | high |
| 30, 31, 32 | ACF and 1D WL methods | Sec. 3.3, 3.6 | matches | medium (31 high) |
| 33, 34 | confinement and Larmor estimates | Sec. 3.4 | matches | medium |
| 35 | mobility reduction | Sec. 3.5 | matches | medium |
| 36, 37, 43 | dephasing mechanisms | Sec. 3.6 | matches | medium |
| 38-42 | WL/UCF comparisons | Sec. 3.6 | matches | medium (42 high) |

Background, low priority: 3, 4, 6-17, 20-23 (records match except as noted above).

Incomplete citations in the text: none found. Uncited relevant work: none named.
