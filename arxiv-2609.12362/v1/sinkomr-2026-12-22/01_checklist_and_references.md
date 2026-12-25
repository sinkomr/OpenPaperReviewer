# Phase 1: Checklist and references

## A. Checklist
Techniques: IR-visible sum-frequency spectroscopy (ad hoc items), ab-initio phonon and topology calculations (ad hoc items), XPS, XRD, AFM, Raman, LEED (supporting; no ad hoc items).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis for the main results available? | C-AVAILABILITY | all |
| P-2 | Are peak positions, widths, amplitudes given with uncertainties and calibration? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Is there a control in which the TSP signal should be absent (other facet, other material, altered termination)? | C-CONTROLS | 1190/1120 bands |
| P-4 | Are adsorbate, contaminant, defect and bulk alternatives tested by measurement? | C-CONTROLS | assignments |
| P-5 | Are processing steps (normalisation, fitting, smoothing, background) described and raw data shown? | C-PROCESSING | Figs. 3d,f,i, 4e,h |
| P-6 | Is the tier-3 claim supported by independent lines of evidence? | C-EVIDENCE | headline |
| P-7 | Do abstract and conclusions stay within the results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do text and figures agree on values, windows and polarizations? | C-CONSISTENCY | pp. 7-13 |
| P-9 | Are the number of crystals, spots and spectra stated, and exclusions disclosed? | C-STATISTICS | Figs. 3i, 4h |
| P-10 | Do the SFS azimuthal patterns obey the selection rules of the stated surface symmetry (rank-3 surface tensor; bulk quadrupole terms)? | ad hoc; benchmark Sipe, Moss, van Driel, PRB 35, 1129 (1987) | Figs. 3g,h, 4f,g |
| P-11 | Is the bulk (quadrupole) contribution to SF from a centrosymmetric crystal excluded? | ad hoc; same benchmark | 1334 peak, all |
| P-12 | Are C-H, C-O and other adsorbate modes in the window ruled out, e.g. by isotope substitution? | ad hoc; benchmark Chin et al., PRB 52, 5985 (1995) | 1190/1334 |
| P-13 | Is the calculated surface mode computed for the terminations and reconstructions actually measured? | ad hoc; benchmark Lee & Apai, PRB 48, 2684 (1993) | Figs. 2, 4 |
| P-14 | Is the surface branch separated from the projected bulk continuum at the probed momentum (q ≈ 0), using measured bulk frequencies? | ad hoc; benchmark Mounet & Marzari, PRB 71, 205214 (2005) | both facets |
| P-15 | Is the topological invariant computed and tied to the observed branch? | ad hoc; benchmark Liu et al., Nano Lett. 22, 2120 (2022) | theory |

No core card was dropped.

## B. Reference triage
Records were checked with verify_citations.py (48 of 49 looked up; Ref. 10 lookup failed with HTTP 429, found by title in OpenAlex). Ref. 30 year differs only by online (2021) vs. issue (2022). Corrections on record: Ref. 24 (doi:10.1038/s41567-022-01915-2), Ref. 25 (doi:10.1038/s42254-019-0060-4), Ref. 47 (doi:10.1038/s41586-020-2305-x); all three are background and no claim leans on the corrected content as far as the text shows.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 14 (Liu 2022, Si) | theoretical basis: nodal lines, nexus, surface states | pp. 2, 6, 11, 14 | matches | high |
| 32, 33 (INS, IXS) | sole experimental support for bulk dispersion | p. 3 | matches | high |
| 41 (Chin 1995) | adsorbate modes, surface bonds | p. 7 | matches | high |
| 42 (Enriquez 2021) | sole support that peaks are separate from adsorbate modes; disorder | pp. 7, 10, 13 | matches | high |
| 40 (Lee & Apai 1993) | C-H/C-O on surfaces | p. 7 | matches | high |
| 31 (Shen book) | SFS theory | pp. 7, 15 | matches | medium |
| 38, 39 | edge-state behaviour under disorder | p. 6 | matches | medium |
| 37 | nexus as two Weyl points | p. 11 | matches | medium |
| 44 (Frauenheim) | (100) 2×1 reconstruction | p. 13 | matches | medium |
| 45 (Su 2026) | interfacial heat transport role of TSPs | p. 14 | matches | medium |
| 46 (Watts 2022) | spin relaxation | p. 14 | matches | medium |
| 13 (Li 2023) | prior topological phonon measurement | pp. 2 | matches | medium |

Background, low priority (records match unless noted above): 1-12, 15-30, 34-36, 43, 47-49.

**Incomplete citations:** "[41-43]" on p. 11 supports "non-Abelian multi-band topology" but Refs. 41-43 are surface-chemistry/electrochemistry papers; [35-37] appear intended.

**Relevant work not cited:** Chin et al., PRB 45, 1522 (1992) (SFG of H on C(111), doi:10.1103/PhysRevB.45.1522); Sipe et al., PRB 35, 1129 (1987) (surface vs bulk nonlinear sources, doi:10.1103/PhysRevB.35.1129).
