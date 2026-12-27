# Verification log

Done in a fresh context: yes
Web access: yes (some hosts are blocked by the network policy; none was needed beyond arXiv texts already downloaded, OpenAlex and Crossref)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Fas et al., arXiv:2407.17912 | full_text | error | other (over-generalised) | patched: the structural-origin conclusion does not cover the line near 184 cm-1 (A3), which their calculation does not follow; added their field-dependent result up to 150 K to B-05 |

Valid: C-002 to C-008 (7 sources). Quotations of C-001 to C-005 were matched against the downloaded arXiv texts (C-001 and C-002 by eye, because two-column extraction interleaves lines); C-006 to C-008 were re-read as abstracts on OpenAlex. Record check: `verify_citations.py` matched seven; its one mismatch (C-001 year) is the arXiv posting year, and Crossref gives Advanced Optical Materials 13, 2402948. Smaller wording fixes under valid sources: C-002 energies are listed for the XMCD spectrum; C-004's remark on electron-lattice interaction concerns the 0-0 energy.

The paper's ref. 7 mismatch was re-checked on Crossref (doi:10.1007/s11434-014-0628-4, first author Fang). Reference numbers named only in the Phase 1 triage table had a record lookup and no statement rests on them, so they have no citation entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | C about 0.109 emu K/mol | 0.109 | M = 52.00+30.97+4x32.06 = 211.21 g/mol; slope 4.55e5/(300-65) = 1936; 211.21/1936 | yes |
| A-03 | d = 6.13 A | 6.13 | 1.2398/(2 sin 5.8 deg) | yes |
| D-07 | offset 9.5 eV | 9.5 | 585.7-576.2 | yes |
| D-04, D-05 | S 0.72-0.87 to "about 150 K"; step "150-170 K" | flat to 140 K; step 140-170 K | Fig. 5f at 300 dpi: points at 40-100, 120, 140, 170 K | no, corrected |
| D-05, D-04 | 83 meV | 83 | 1239.84/915 - 1239.84/975 = 1.355-1.272 | yes |
| D-03 | figure gives about 32 meV against 29 | 25-36 meV; mean about 29.5 | Gaussian centres 912.0, 934.5, 960.5, 979.7 nm (40 K) and 913.7, 933.5, 954.3, 973.5, 995.4 nm (120 K) | no, corrected |
| B-09 | six values differ by 20% or more | table below \|d\|/2.25 for B1, B3, A3, B4, A11 | 0.31/2.25=0.14; 0.62/2.25=0.28; 3.9/2.25=1.73; 0.19/2.25=0.08; 2.1/2.25=0.93 | no, restated; A6 is explicable by phi<1 |
| E-04 | differences 27: +0.28/+0.05/-0.04; 90: +0.60/+0.30/+0.35; 104: +0.27/+0.08/-0.07 (290/40/10 K) | +0.28/+0.05/-0.04; +0.59/+0.29/+0.37; +0.26/+0.08/-0.07 | pixel positions of markers in Fig. 7 | yes (within 0.02) |
| E-03 | 104 cm-1 widths match the control | yes | Fig. 8 read by eye: 1.12/1.18, 1.20/1.23, 1.33/1.36 | yes |
| C-05 | 4.54, 4.58, 3.14, 1.9, 1.45 x1e-5 A | same | Fig. 4b read by eye | yes |
| B-07 | A4, B5 flatten by 0.2-0.3 cm-1 | 0.35, 0.25; A10 about 0.2 | Fig. S5 data against curve at 4 K | yes, A10 added |

## 3. Quotations

All 44 claim texts were matched with `build_claims.py --paper`: 42 exact, D-04 as words only and B-05 not found. Both were checked by hand against the layout text and are verbatim (a symbol in D-04; a line-break hyphen in B-05).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for C-05, D-02, D-04 and E-01. Section 7 of `00_extraction.md` named headline claims by wrong ids (F-04, D-06, F-07 for F-01, D-05, F-02); fixed. The counts lines of groups C and D were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (Critical) | Raman is a local probe; CrS6 modes, the b anomaly and XAS point to distortion | partly | answered in the block; verdict and severity kept | — |
| D-05 (Critical) | S jumps from 0.23 to 0.81 between 170 and 140 K, next to the 120-140 K range called T* | partly; step was mis-located | answered with evidence; kept | — |
| E-04 (Critical) | All three modes and both widths leave their curves in the heterostructure only | yes, strengthened with digitized differences | kept | — |
| E-06 (Critical) | Same as E-04, with T* marked in Fig. 8 | yes | kept | — |
| F-02 (Critical) | Correlations and b anomaly make the chain plausible; a narrower spin-phonon statement holds | partly | answered in the block (the surviving part is B-05 and has neither link); kept | — |
| B-04 (Major) | Departures below about 130 K are visible | yes | kept | — |
| B-05 (Major) | Correlations (ref. 59); field-dependent shift above TN in ref. 29 | field result was missing | answered with evidence; kept | — |
| B-07 (Major) | P-S departures are weak, not "strong" | partly | answered (they match B4 and B1; A10 and Table 1 added); kept | — |
| B-09 (Major) | A fitted gamma allows phi<1 and so larger lambda | no | answered: explains A6 only; block restated; kept | — |
| C-04 (Major) | Plateau at 115-145 K and photocurrent fall span T* | partly | lowering to Minor considered; the rubric's headline rule requires Major for a Partially Supported headline claim; wording widened | — |
| C-05 (Major) | A fall does begin near T* | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 4b: flat 200-150 K, lower at 100 K. Sec. 6 claims only that the changes appear in optoelectronic profiles, which holds without suddenness; distortion is carried by B-06 |
| D-02 (Major) | The paper puts the 4T2 band outside its range; its conclusions use the low-temperature spectra | no | severity Major to Minor | Sec. 3D (4T2 sentence), Fig. 5b,c: the assignment holds for the spectra the conclusions use |
| D-03 (Major) | 29 meV is the average spacing and B4 is at 29 meV | partly; 32 meV was wrong | reasoning corrected; kept (mode not identified) | — |
| D-04 (Major, was High confidence) | The rise sits next to the paper's 120-140 K range | no | verdict Contradicted to Partially Supported; confidence High to Medium; severity kept | Introduction (T* "around 120-140 K"), Fig. 5f: step between 140 and 170 K |
| D-06 (Major) | LT curve is wider on both edges, against thermal broadening | no | answered in the block; kept | — |
| E-02 (Major) | The control data are smooth | yes | wording corrected (104 cm-1 curve bends slightly); kept | — |
| E-03 (Major) | Departures from the fit are as stated | yes | kept | — |
| E-01 (Major) | A shift shows the layers are not independent; the magnetic argument rests on temperature dependence | no | severity Major to Minor | Sec. 4B opens the proximity test on temperature dependence (Figs. 7, 8); the room-temperature shift needs only a caveat on strain and substrate |
| F-01 (Major) | Anomalies in several probes above TN | yes | kept (PL range corrected) | — |
| F-05 (Major) | Heterostructure data support novelty | yes | kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fas et al. structural conclusion applied to all modes; magneto-Raman result omitted | narrowed and added | 03 (B, F), 04/ref_29, 06, citations.json | B-04, B-05, F-02, B-06 | no |
| 2 | Huang-Rhys step placed at 150-170 K; 170 K fit assumed to be two-peak | 140-170 K; only the 300 K fit is shown | 00, 03 (D, F), 06 | D-04, D-05 | D-04 yes |
| 3 | "Figure gives about 32 meV" (40 K pair only) | spacings 25-36 meV, consistent with 29 average | 03 D, 05, 06 | D-03 | no |
| 4 | B-09 count and comparison | restated as a lower bound | 03 B, 06 | B-09 | no |
| 5 | Control curves "straight" for all modes | 104 cm-1 curve bends slightly | 03 E, 06 | E-02 | no |
| 6 | E-04 differences called smooth | scatter 0.1-0.15 cm-1; 90 mode flat | 03 E, 06 | E-04 | no |
| 7 | A10 counterexample missing | added | 03 B, 06 | B-07 | no |
| 8 | Verdict and severity changes of section 5 | applied | 03, 06, claims.json | C-05, D-02, D-04, E-01 | C-05, D-04 |
| 9 | Headline ids in extraction | fixed | 00 | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the superseded statements. No source was removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006 to C-008 were read as abstracts only; D-08 is Cannot Evaluate because the abstract of C-006 does not settle it.
