# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open among those confirmed. Two entries were never opened beyond their record and stay unverified:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Takabatake et al. 1992 ([40]) | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-012 | Raymond et al. 1998 ([38]) | metadata | could not open | none | kept as unverified; C-04 marks "as inferred previously" as unchecked |

Valid: C-001 to C-010 and C-013 to C-015 (13 sources). All 15 records matched the DOI lookup. Quotations from C-002, C-006 to C-010, C-013 and C-014 were matched against the arXiv PDFs; abstracts of C-001, C-003, C-004, C-005 and C-015 were fetched again from OpenAlex. In C-006 a search found no statement that a factor of 60 is common.

## 2. Numbers

Fig. 3 was digitised again from the vector graphics with an independent calibration (38-39 points per series and panel). Fig. 2 was read again from a 300 dpi render by matching pixel colours to its colour bars.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-4 | thermal factor at 0.5 meV: 4.5 (23 K), 2.6 (12 K) | 4.48, 2.61 | 1/(1 - exp(-E/kT)), k = 0.08617 meV/K | yes |
| C-01, I-4 | 12 K/0.3 K at 0.7-1.5 meV: raw 2.3-2.7, corrected 1.5-1.8 | 2.27-2.71, 1.49-1.78 | mean of points per panel, times 1 - exp(-E/kT) | yes |
| C-01, I-4 | 12 K/0.3 K at 0.12-0.7 meV: raw 1.8-2.8, corrected 0.6-0.9 | 1.84-2.83, 0.59-0.90 | same | yes |
| C-01, I-4 | with 0.01 subtracted: 2.1-2.7 and 0.8-1.4 | 2.06-2.77 and 0.75-1.44 | same | I-4 corrected to 2.1-2.8 |
| E-08 | corrected 12 K/23 K about 1.0-1.3 | 1.03-1.42 by energy bin | same | corrected to 1.0-1.4 |
| B-10 | 23 K 3-4 times 0.3 K "below about 2 meV" | 2.8-4.0 below 1.5 meV; less above | same | range corrected to below 1.5 meV |
| D-05 | measured drop (0 0.5 L) to (0 1 L) at 4 meV at least 4; calculated about 1.2 | at least 5; 1.2-1.3 | colour-bar matching, Fig. 2B, C, F, G | yes |
| D-04 | Fig. 2E at 2 meV 4.8-5.4 at every K, no zone-centre maximum | 4.9 at K = 0.5, 6.4 near K = 0.13; 1.7 against 3.2 at 1 meV | colour-bar matching, 97 values of K; the drawn tick marks distort K < 0.08 at 2 and 4 meV | **no**: finding reversed |
| D-03 | about 15 at K = 0.5, 12 near K = 0 and 1 at 4 meV | 15.1; 11.4-12.1 | same | yes |
| B-14 | polarisation factor about 0.65 at (0.6 0.5 0) (added here) | 0.65 | 1 - (Qa/Q)^2, Qa = 0.500, Q = 0.846 per angstrom | added |
| E-03 | 7 meV is 40-75% above 4-5 meV | 40-75% | 7/5, 7/4 | yes |

## 3. Quotations

All 41 claim texts were matched against the paper's text: 39 exactly, 2 (A-02, D-04) ignoring numbers and symbols; both were checked by hand and agree (D-04 spans a page break). Every double-quoted string of eight or more characters in the synthesis, methods and scrutiny files was found in the paper or in a recorded source quotation.

## 4. Consistency

claims.json was rebuilt from the blocks and the synthesis table regenerated from claims.json. The build script reports no problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (was Unsupported, Critical) | the text only says the agreement "suggests" the origin, concedes gaps, and Z is comparable to DMFT | partly | verdict lowered to Partially Supported, severity to Major | pp. 5-7 (agreement at (0 0.5 0), hedged wording) and p. 10; with D-04 reversed, Fig. 2E also shows the low-energy rise near the zone centre. A candidate origin survives; an established one does not |
| D-05 (was Contradicted, Major) | peak energies are nearly flat in both; the paper concedes stronger momentum dependence in the data | no | verdict lowered to Partially Supported; severity kept | p. 6 and Figs. 2C, 2D: flatness in energy holds; energy and strength at (0 1 L) still disagree |
| D-04 (was Contradicted, Major) | Fig. 2E does show more low-energy intensity toward the zone centre | no | verdict lowered to Partially Supported, severity to Minor | Fig. 2E and pp. 5-6: the stated increase is there; only a separate 2 meV mode is not |
| D-03 (was Major) | the paper states that the data disperse more than the calculation | no | severity lowered to Minor | p. 6, "the data shows a stronger momentum dependence than in the calculations": a stated limitation; its weight for the origin claim is carried by D-06 |
| D-01 | Z = 1/60 is comparable to the DMFT result | no | added to the block; confidence lowered to Medium; severity kept | p. 10 gives no value, so it does not answer the objection |
| B-10 (was Major) | the maps are called estimates, unsubtracted maps are shown, and the gap is argued elsewhere | no | severity lowered to Minor | Figs. 1D-I show the same dispersion; p. 5 argues the gap from Figs. 1 and 3. Conclusions stand with a caveat on reading Figs. 2A-D |
| C-01 | the 0.3 K spectra alone are lower near 1 meV than above; in-gap states are already acknowledged | no | answered in the block and I-4; kept Major | p. 5 and Fig. 3 support a partial gap, which is the narrower form already given |
| C-02 | the depletion survives correction at all six wavevectors | yes (C-02, I-4) | none; Major kept because the abstract's and caption's evidence needs the correction and a background | — |
| E-06 | a direct gap and index are shown; the full gap may open at lower T | yes (E-02, E-06) | none | — |
| F-01 | heavy-band and topology steps hold in weaker form; p. 7 says H^t resembles DFT+U | yes, extended | none; blocked-by removed, as it fails on its own ground | no passage ties the measured spectra to the topological property |
| F-02 | the title and p. 7 describe a semimetal with a direct gap; a full gap may open below 9 K | yes | none; Critical kept | a semimetal is not a weaker form of an insulator, and p. 3 and pp. 6-7 contradict "insulator" |
| F-03 | "manifestation" means only that a state theory calls topological is seen | yes, extended | none | p. 8 leaves surface states to future work |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 said Fig. 2E has no zone-centre enhancement; it does below about 2.5 meV | block rewritten; synthesis corrected | group_D, 05_methods (P-2), 06_synthesis | D-04, D-06, D-03 | yes, D-04 |
| 2 | D-05 treated energy-flatness agreement as contradicted | verdict and wording narrowed; polarisation noted | group_D, 06_synthesis, ref_34 | D-05 | yes |
| 3 | D-06 rated as not standing in any form | lowered after the defence pass; main problems reordered | group_D, 06_synthesis | D-06 | yes |
| 4 | D-03 and B-10 rated Major | lowered to Minor | group_B, group_D, 06_synthesis | D-03, B-10 | no |
| 5 | Replies from the paper not addressed | added to the blocks | group_C, group_D, group_F | C-01, D-01, F-01, F-02, F-03 | no |
| 6 | Ranges in I-4, E-08 and B-10 slightly off | corrected | group_B, group_E, 06_synthesis | B-10, E-08 | no |
| 7 | B-14 did not use the reported polarisation | estimate added; C-004 uses extended | group_B, citations.json | B-14 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 ([40], the 9 K coherence temperature the paper quotes; E-02 does not rest on it) and C-012 ([38], the words "as inferred previously" in C-04).

Also not verified: Figs. S1-S8 (not supplied); the Sn 3d binding energy in E-09 (recalled); the sources read as abstracts only (C-001, C-003, C-004, C-005, C-015); published versions of sources read on arXiv.
