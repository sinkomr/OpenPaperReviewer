# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning behind them)
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012 (11 sources). The id C-007 is not used anywhere in the folder.

Records: `verify_citations.py` matched eight on the first pass, and C-010 and C-012 on a retry after a rate limit. C-005 reports a year mismatch only: the arXiv posting is from 2004, the chapter from 1991. Quotations were compared with the opened text of each source; those not matched by script because of line breaks or symbols (C-003, C-004, C-006) were found by search. The statements resting on C-001, C-002, C-006 and C-008 were checked against the source passages, including the unit conversion behind "the charging-energy form if G_A is in units of e^2/hbar". C-009's quotation is the title of the preprint, which differs from the published title; the wording in A-07 now says so.

## 2. Numbers

Plotted values were extracted again from the PDF's vector drawing with a second parser (pdfplumber) and separate scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 (Contradicted) | Tc about 0.7 K at v = 2.0, 1.2 K at 2.35 | 0.65 K at v = 1.98, 1.22 K at 2.34 | Fig. 1d marker positions | yes |
| A-10, D-06 | 3.85 kOhm at 6 K, 3.96 at 3 K, 4.11 at 7.5 K | 3.85 (6.1 K), 3.96-3.98 (2.8-3.1 K), 4.11 | Fig. 1b markers; (3.98-3.85)/3.85 = 3% | yes |
| B-02 | 0.345 T is not the crossing; crossing 0.359 T, 3.94 kOhm | at 0.345 T the 0.54-0.95 K curves coincide at 3.87 kOhm; four curves closest at 0.36 T, 3.95 | interpolated Fig. 2b markers, both field signs | partly: wording corrected |
| B-03 | 3980/6453 = 0.617; crossings 3.94-4.12 kOhm | 0.617; 3.87-4.12 (0.60-0.64) | h/4e^2 = 6453 Ohm | lower end corrected |
| B-04 | minimum at 2.9; 2.05-4.5 within 1.5 times; 4/3 worse | minimum 2.95; 2.05-4.55; rms 0.036 at 4/3, 0.016 at 2.3, 0.013 at minimum | own collapse, 0.3-0.95 K, positive field (negative field gives a similar or wider range) | yes |
| B-04 | 0.95-1.9 K prefer about 0.8 | 0.6 when the search range is widened | the old value sat at the edge of the search range | no: now "below 1" |
| B-04 | Fig. 2c differs from Fig. 2b by 1-2% rms, up to about 5% | 0.30 K: 2.0-2.3% rms, maximum 5.3% | Fig. 2c markers against Fig. 2b/3.98 kOhm | yes |
| C-02 | 6.87, 6.46, 6.59, 6.61 kOhm at 0.10-0.30 K; 6.04 at 0.4 K; 1.73 and 1.64 Rc | 6.89, 6.48, 6.60 and 6.05; 1.73 and 1.64-1.65 | Fig. 2a inset and 3e markers; (6.87-6.46)/6.6 = 6% | yes; the range in the synthesis corrected to 6.5-6.9 |
| C-06 | slope about 40 Ohm/T; 254 Ohm/T and 1.27 kOhm/T for single bands | 43 Ohm/T; 254 and 1270 | 1/(ne) with n = 2.455e16 and 4.91e15 m^-2 (twist 1.30 deg) | yes |
| E-02 (Contradicted) | 0.5 T 5.35 / 6.50; 1 T 6.72 / 9.56 kOhm | 5.37 / 6.52; 6.73 / 9.59 | Fig. 4b, 4c after removing 1 kOhm offsets; backgrounds agree within 0.12 kOhm | yes |
| D-01 (Contradicted) | peaks at -60 and +58 nA | -60.6 and +58.1 nA | Fig. 3a | yes |
| C-05 (random) | -1.03 kOhm per ln T, rms 0.069 | -1.03, rms 0.071 | fit 0.3-3 K at 1 T | yes |
| C-11 (random) | about 0.16 nW | 0.156 nW | (200 nA)^2 x 3.9 kOhm | yes |
| D-03 (random) | 4.6 T is about 6 K | 6.2 K | 2 x 5.79e-5 eV/T x 4.6 T / k_B | yes |
| B-05 (random) | T^(1/2.3) changes by 1.76 | 1.76 | (1.1/0.3)^(1/2.3) | yes |

The exact mirror symmetry of Fig. 2b (Topic 1 of the methods file) was confirmed: the two field signs coincide about a centre within 0.001 T of the zero used here.

## 3. Quotations

All 53 claim texts were matched against the paper's text: 51 exact; A-03 matches as words and was checked by hand; B-09 failed only because the extraction dropped the hyphen in "doping-driven". Both are verbatim. Quoted passages of 25 characters or more in the registry, blocks, methods file and synthesis were also matched; all are in the paper. One location was wrong: the sentence saying the critical resistance need not be universal is on page 5, not page 4.

## 4. Consistency

`claims.json` was built from the registry and the blocks by `build_claims.py` (0 problems). The synthesis table was updated for A-06, E-01 and E-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The abstract says "density-wave-like": a description of a maximum, visible in Fig. 1a and plain under field | no | verdict raised to Supported; severity Major to none | Fig. 1a and 1f (p15): a maximum near v = 2.5 at T > 2 K and at 2-4 T. The attribution is a separate claim (A-07), and the conclusions (p9) do not rest on a density wave |
| A-10 | T* forms a dome in Fig. 1d, the same 6 K appears in the field-on state (Fig. 3e), and the paper calls it a suggested scenario | yes (A-10, C-09) | none: a shared normal-state turnover is not a detection of pairs, and the abstract states the scale as observed | — |
| A-12 | p4 offers a "scenario", by analogy with other superconductors | yes | none | — |
| B-03 | p5 already says Rc need not be strictly universal | yes | none: the abstract still says "universal" | — |
| B-04 | The stated window is 0.3-1.1 K, where the collapse at 2.3 is good | partly | answered with evidence (window noted, preference of higher isotherms restated); Major kept, since 2-4.5 fits about as well and no uncertainty is given | — |
| B-07 | The exponent matches quantum percolation (B-06) | yes | none | — |
| B-08, D-04 | Supplementary Notes 3 and 7 hold the evidence | yes | none: the notes are not available and the universality wording rests on them | — |
| B-11 | Several independent indications agree: Rc near h/4e^2, ln T, zero-bias peak, small Hall signal, exponent | yes | none: none of them detects pairs; the field-driven transition stands | — |
| C-02 | R does flatten relative to ln T (Fig. 3e), "around" allows a few percent, and Note 6 may address heating | yes | none: intrinsic saturation is used for the ground state and the main text gives no thermometry | — |
| C-06 | The paper says the Hall signal only "further supports" | yes | none | — |
| C-08 | [67] does give a logarithmic renormalization of inter-grain tunnelling by phase fluctuations, and p8 names it the Coulomb-blockade channel | yes | none: the paper uses it for a localized-pair reading, which the theory does not contain | — |
| C-11 | "Naturally interpreted" is hedged | yes | none: the conclusions state the reading as established | — |
| D-03, F-03 | The observations in both orientations and the tunability are real | yes | none: the narrower forms are what the review grants | — |
| D-06 | p7 identifies the regime above 6 K as itself quantum critical, so equality with the normal state is expected | partly | none: no scaling or noise observable shows criticality | — |
| D-07 | Both sides converge to one value | yes | none: this happens with or without surviving pairs | — |
| E-01 | p8 claims only "a qualitative agreement" and refers parameters to the supplement | no | severity Major to Minor | p8, Sec. II D: "exhibiting a qualitative agreement with the experimental data". The narrower statement is the paper's own; the mechanism drawn from the model is judged in E-04 |
| E-02 | Only shape is meant, as "qualitative agreement" says | partly | none: the next sentences say "well fitted" and draw "powerful evidence" from it | — |
| E-04 | It is offered as a model | yes | none: the conclusions state it as what the field does | — |
| E-05 | The sentence defines a phenomenological model, drawn as a schematic | no | severity Major to Minor | p7-8, "We first establish a phenomenological model", and Fig. 4a. The conclusions draw on the mechanism (E-04), not on imaged puddles |
| F-01 | Phase fluctuations are expected at a 2D BKT transition, and the data are compatible with them | yes | none: compatibility does not establish an organizing principle linking to a Bose insulator that is not shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 rated more harshly than its wording supports | Supported, no severity; issue I-8 removed | group_A, synthesis, methods, claims.json | A-06 | yes |
| 2 | "0.345 T is not the crossing" was too strong and the 3.87 kOhm coincidence there was missed | restated: no crossing is at both 0.345 T and 3980 Ohm | group_B, methods, synthesis | B-02, B-03 | no |
| 3 | "prefer about 0.8" was a search-range edge and ignored the paper's window | "below 1", window stated | group_B, synthesis | B-04 | no |
| 4 | Page 4 cited for the universality caveat | page 5 | group_B, synthesis, checklist | B-03 | no |
| 5 | Saturation range 6.5-7.0 kOhm | 6.5-6.9 | synthesis | C-02 | no |
| 6 | E-01 and E-05 rated Major although the paper frames them as qualitative or model statements | Minor; moved to section 4 | group_E, synthesis, claims.json | E-01, E-05 | no (severity only) |
| 7 | Arora et al. title given as the published paper's | "preprint title" | group_A, citations.json | A-07 | no |
| 8 | Citation verification set to partial although every source relied on was opened | all; the limits line says the paper's other references were not checked | synthesis, run.json | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read in the passages relevant to each claim, not necessarily end to end. References of the paper that the review lists in its triage but relies on for no verdict were not opened.
