# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. One source named in E-01 (ref 19) had no entry in the citations table; it was added as C-006 after its abstract page was opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records for C-001 to C-005 matched with `verify_citations.py`; the C-006 DOI was looked up separately and matched. Quotations for C-001 to C-005 were re-found in the downloaded preprints; the main statements attributed to C-001 (transmission method, peak energies, 50 (46) and 39 meV), C-002 (about 3 ps, temperature independence, umklapp, full-filling interband slowing), C-003 (no tanh law in the preprint), C-004 (phases defined by filling) and C-005 (0.36 ps component, probe-energy-dependent rate) agree with the text read.

A web search on E-02 showed no spectrally resolved mid-infrared study of these low-angle resonances among the result titles and summaries. Those results were not opened and support no statement in the review; E-02 stays at Low confidence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-9 | 2.1× and 1.18 (TBG) | 2.11, 1.18 | 6.0/2.85; 6.0/5.1 | yes |
| D-03 | MLG about 6×, difference 1.45 | 5.8, 1.45 | 1.75/0.3; 1.75 − 0.3 | yes |
| D-07, I-10 | 1.6× and 3.6× | 1.56, 3.57 | 2.0/1.28; 1.0/0.28 | yes |
| C-09, I-4 | about 10 meV | 9.8 meV | 6.58e-16 eV·s × 2.1e4 m/s × 2π/8.9e-9 m | yes |
| A-02, I-6 | 0.29, 0.31, 0.39, 0.41 eV | 0.294, 0.313, 0.392, 0.411 | 4.75 tanh(0.0413 θ) | yes |
| A-03, I-7 | 1.67°, 1.74°, 2.23° | same | roots of the S3 quadratic for 0.30, 0.32, 0.44 eV | yes |
| A-01 | 1.88 and 9.40 nm | same | 0.246 / (2 sin(θ/2)) | yes |
| D-04 | ν = 3.85 | 3.85 | C = 3.84e-4 F/m²; n = CV/e at 21 V; × 7.65e-17 m² | yes |
| D-03, Topic 5 | about 5 MV/cm | 5.1 | 46 V / 90 nm | yes |
| C-10 | 2.4 against 1.6° | 2.4 | 0.19/0.08 | yes |
| C-10 | times "at or below half" the width | no for 0.13 ps | half of 0.16-0.18 is 0.08-0.09 | no, corrected |
| Topic 2 | fast times "at or below" the width | no for 0.19 ps | 0.19 > 0.18 | no, corrected |

Figure values behind D-03, D-07, B-01, C-05 and A-09 were looked at again on the 300-dpi crops.

## 3. Quotations

All 38 claim texts were matched against the paper text: 36 exactly and 2 ignoring symbols (A-01, A-09), checked by hand. A-01 was not verbatim: its first fragment ("for twist angles θ ≤ 7.5°") is not in the passage quoted. It was cut to the sentence on p. 8. A-09 matches apart from a line break in "∼60-90". Shortened quotations in the headline table of the synthesis end in "...".

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | Small mini zone, Fig. 3c and umklapp cooling in Ref. 17 make interzone scattering the natural route | yes, I-1 | none | — |
| A-02 | Fig. S4 and Li et al. support a moiré-band transition | yes, I-6 | none | — |
| A-05 | Hexagon-edge angles are independent of the curve | yes: the curve was adjusted to them (p. 2, SI S3) | none | — |
| A-09 | Fig. 5c gives about 88 meV from the continuum model | yes, I-5 | none | — |
| B-01 | Figs. 2b, 3d, 3e show about 5, 3.8 and 4.5 | yes: these are at three angles; Fig. 5a is non-uniform and no spread is given, so "uniform" has to go | none | — |
| C-01 | The 0.19 ps component carries 85% of the amplitude | yes, I-2 | none | — |
| C-04 | Fig. 4d shows MLG as nearly straight on a log scale | no | answered with evidence; confidence High to Medium | — |
| C-06 | The slow times are both about 2 ps, which is enough for the assignment | partly | severity lowered, Major to Minor | p. 3 ("τsc =1.9 ps in TBG") and Table S1 (1.81-1.89 against 2.18-2.29 ps): the slow component stays supercollision-like without the shared trend |
| C-07 | 86% amplitude at resonance | yes, I-2 | none | — |
| C-09 | High-order umklapp supplies the momentum (Ref. 17) | yes, I-4 | none | — |
| D-01 | 2× at 298 K is inside "2–3" | yes, I-9: the upper end rests on Fig. 5d and not on filling | none | — |
| D-03 | The arrow spans about 3 units | yes, I-9 | none | — |
| D-07 | The change above neutrality is several times larger than in bilayer | yes: 3.6×, not 10× | none | — |
| E-04 | 1.6° and 7.5° differ relative to their monolayers | yes, I-6 and the E-04 block | none | — |

C-05 (Minor, Contradicted) was also tested: Fig. 4d supports "faster" at 0.55 eV although Table S1 does not.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 quotation was not verbatim | Cut to the p. 8 sentence | registry, claims.json | A-01 | no |
| 2 | C-05 used Table S1 for "not faster" without saying Fig. 4d shows the opposite | Disagreement stated; confidence Medium | group_C, synthesis, claims.json | C-05 | no |
| 3 | C-04 did not answer the near-straight trace in Fig. 4d | Answered; confidence Medium | group_C, synthesis, claims.json | C-04 | no |
| 4 | C-06 rated Major though the assignment stands on the ~2 ps value | Severity Minor; moved from I-3 to section 4 | group_C, synthesis, claims.json | C-06 | no (severity only) |
| 5 | Fast times said to be at or below half the width (C-10) and at or below the width (Topic 2, synthesis) | Wording corrected | group_C, methods, synthesis | C-10 | no |
| 6 | Ref 19 cited without a citations entry | C-006 added | citations.json, group_E, synthesis | E-01 | no |
| 7 | C-002 angle given as 1.1-1.2° (second device and main device are 1.08° and 1.24°) | 1.1-1.24° | group_C | C-02 | no |
| 8 | C-003 entry did not say what it is confirmed for | Note added | citations.json | — | no |
| 9 | I-9 "changes by more" | "changes by a larger factor" | synthesis | D-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; preprints were read.
