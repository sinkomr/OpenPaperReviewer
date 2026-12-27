# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open. One attribution in the review's own wording was wrong: it presented "single-crystal particles" as something C-001 reports, while that description comes from the paper under review (see correction 2).

Valid: C-001, C-002, C-003, C-004, C-005 (abstract; supporting quotations re-read on OpenAlex or Semantic Scholar), C-006 (record valid; abstract opened; unverified for the equations it is cited for) (6 sources). `verify_citations.py` matched all six records.

Full text: not reached. link.aps.org and sciencedirect.com returned 403, dspace.mit.edu was refused by the network proxy, and hdl.handle.net did not resolve. No workaround was tried.

Reference list of the paper: the record check was re-run on the 47 extracted identifiers: 42 matched, 4 lookups failed, and reference 49's extracted identifier (with page-footer text attached) was not found; its clean DOI matches (C-006). The "all 47 match" statement rests on Phase 1 for the 4 failed lookups.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-15, I-3 intercept of Fig. 9b line | 235 J/kg; 8-9 K | 260 J/kg; 9-12 K | line ends about (0.0069, 373) and (0.033, 810) at 600 dpi: slope 16 700; intercept 373 - 0.0069 x 16 700 = 258; /28 = 9, /21 = 12 K | no, corrected |
| C-15, C-03 (Fig. 8b) | 83, 105, 127 µm: 17, 18, 17 K; powders 17-26 K | same | read at 300 dpi | yes |
| C-13 (Fig. 8a, c) | near zero at 13-30, 38, 49, 54 µm; 6 K at 32 µm | same | read at 300 dpi | yes |
| C-06 | 20.1, 19.2 K at 127 µm; 20.3, 17.8 K at 105 µm | same | read at 300 dpi | yes |
| A-03 | ratios 3.9 and 1.8 | 3.87, 1.81 | 14.7/3.8; 14.7/8.1 | yes |
| B-11 | about 22 J/(kg K) | 22.0 | 52 x 9.6 / (5/60) / 272 (peak height not re-read) | yes (arithmetic) |
| C-08 | Ms 241-248 K | 245, 248, 241 K | Tt - hysteresis/2 for 13, 17, 19 µm | yes |
| E-03 | ratio 21-42 J/(kg K); 2.2 without outlier | 27-29 small particles, 42 outlier, 21-23 large; 857/385 = 2.23 | Fig. 9a / Fig. 8b | yes |
| 05_methods Topic 1 | Ni 51.0/35.4/13.6 or 49.9/36.6/13.6 | same | moles from 0.98 kg Ni, 4.30 kg NiMn, 1.72 kg Sn | yes |
| E-01 | Eq. 4 is twice one branch | same | T_A - T_M = 2 E_fr/Δs at equal fraction | yes |

## 3. Quotations

All 59 claim texts were matched mechanically against the paper text: 55 exact, 4 not found (C-01, E-02, E-03, E-05). These are Minor or Cannot Evaluate claims; C-01, E-02, E-03 and E-05 were nevertheless seen in the text, split by page footers, figure captions or equation symbols. Short quotations in the Major findings ("may act", "single-crystalline or oligocrystalline", "approaching a minimum of approximately 17 K") were found. Page references for these were checked with a per-page text extraction.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` after the rebuild (`build_claims.py`: 0 problems).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | EBSD maps and size distributions show the trend; grain size is constant, so fewer grains in smaller particles follows; the paper itself says "single-crystalline or oligocrystalline" | no: the missing counts are a caveat (A-02), and the claim is a qualitative trend | verdict raised to Supported, severity removed (was Partially Supported, Major) | Fig. 2a-e and Sec. 3.1, p. 5; p. 12; supplement S6. The trend as written needs no narrowing |
| C-13 | Larger jumping particles can be single-crystalline; size alone does not fix the pathway | partly | answered with evidence; verdict and severity kept (crystallinity of measured particles not shown; the one checked small particle has three crystallites); confidence to Medium | p. 10, p. 13 answer only the 38-54 µm part |
| C-15 | Text says "approaching a minimum"; 81-127 µm all 17-19 K | no | answered; kept (abstract says "lower limit"); confidence to Medium | — |
| F-02 | Grain size roughly constant while particle size varies; single particles vs powder | partly | answered in the block; kept (grain number still moves with size) | — |
| F-03 | Variation over 40-127 µm and jumps above 30 µm are compatible with grain number as the variable | no | counter-argument withdrawn; verdict and severity kept on the confounding and on p. 13; confidence to Medium | — |
| F-04 | Discussion says "seems to"; Taubel et al.; Fig. S4 | yes | none | — |
| F-05 | Discussion says "may"; Zhang and Lago support scarce sites | yes | wording on C-002 corrected; confidence to Medium | — |
| F-06 | Discussion says boundaries "may act"; surface nucleation is seen | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 narrowed for a caveat that does not change the claim | Supported, no severity | group_A, synthesis, methods, claims, citations | A-05 | yes |
| 2 | "Single-crystal particles" attributed to C-001; thin-film mechanism omitted | attribution given to the paper; substrate friction stated | group_F, synthesis, ref_32, citations | F-03, F-02 | no |
| 3 | Fig. 9b intercept misread | 260 J/kg, 9-12 K | group_C, synthesis | C-15 | no |
| 4 | F-03 used variation in the multi-grain range as counter-evidence, which does not discriminate | withdrawn | group_F | F-03 | no |
| 5 | C-13/I-1 did not answer the paper's explanation of 38-54 µm jumps | added | group_C, synthesis | C-13 | no |
| 6 | "Both support fewer potent sites" overstated the Lago abstract | reworded | group_F | F-05 | no |
| 7 | Plain-language summary said "grains" for particles | "powder particles" | synthesis | — | no |
| 8 | E-05 registry listed [32] for a sentence with no citation | "none" | registry | E-05 | no |
| 9 | Missed: p. 5 text swaps the Fig. 2 colours | noted as cosmetic | synthesis | — | no |

Confidence changed from High to Medium for C-13, C-15, F-03, F-05.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Shamberger and Ohuchi), for Eqs. 3-4 as the paper attributes them (E-01, judged on the reviewer's own derivation). Also unchecked: the 1/D law and sub-10 µm regime attributed to C-003 (G-01, Cannot Evaluate) and the 5000 µm3 threshold attributed to C-002 (G-03).
