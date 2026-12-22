# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Johrendt and Mewis, Z. anorg. allg. Chem. 628, 2671 (2002) | metadata | could not open | none | keep as unverified; only D-07 (Supported, resting on C-001) mentions it |
| C-008 | Shannon, Acta Cryst. A32, 751 (1976) | metadata | could not open | none | keep as unverified; A-08 stays Low confidence, radius difference marked as recollection |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). No cited source was found misattributed, unsupported or nonexistent.

- Record lookup: C-002 flagged a year mismatch (arXiv record 2019, journal 2018). The journal year is right; a note was added.
- C-001, C-002, C-003 were re-searched in the full texts fetched in this run's folder (Bi4 coordinates, χint, core estimates, ΘR, N(EF); "insulating bulk"; α and β Pd–Bi Tc). C-004, C-005, C-006 were checked against their OpenAlex abstracts.
- Every outside source named in phases 1 to 6 has an entry in the citations table. Refs 1, 2 and 8, matched by record lookup in the triage, support no statement of the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 shortest Bi–Bi | 3.264 Å; 3.104 Å with Bi4 | 3.264; 3.104 | all Pbam images of Table II, plus Bi4 from C-001 | yes |
| A-05 composition | 12 Bi per cell | 12 | three 4h sites | yes |
| A-05 parameters | about 41, +6 = 47 | 41, 47 | Yb1 4, six sites × 6, less Bi1 U22, plus scale and extinction (assumed) | yes |
| C-10 C/T at 10, 19.9 K | 2.31, 6.08 | 2.308, 6.082 | 9·15R(T/θ)³∫x⁴eˣ/(eˣ−1)²dx/T, θ=107.5 K | yes |
| C-10 fit of red curve | 9.6 atoms, γ=0.031, rms 0.0015 | 9.59, 0.0308, 0.0015 | curve re-digitised from the Fig. 4 crop | yes |
| C-10 θD with 15 atoms | ≈125 K | 124–125 K | values at 5 and 10 K, γ=0.031 | yes |
| D-04 | 1%; 8% | 0.92%; 8.3% | 5.46/5.41; 5.86/5.41 | yes |
| B-02 Curie estimate | +2.6e-2, about 60 times | 2.57e-2, 57 times | 3×2.57/300; /4.5e-4 | yes |
| B-06 subtraction | 1.26e-4; −5.3e-4 | 1.26e-4; −5.26e-4 | (2/3)µB²N_A N(EF) | yes |
| C-02 | 3.8 | 3.80 | 24.3/6.4 | yes |
| C-04 phonon term at 6 K | ≈0.002 µΩ cm | 0.0019 | Bloch-Grüneisen integral | yes |
| E-05 velocities | 0.76, 0.82e5 m/s | 0.76, 0.82 | ℏv/ℏ | yes |

Fig. 4 was looked at again; C/T of about 1.5 at 10 K and 3.9 at 20 K is as read. Table II was checked on the page image: it has no Bi4 row.

## 3. Quotations

All 46 claim texts were matched mechanically against the paper's text: 44 exact. A-02 and C-11 were not found by the match (a line-break hyphen in "FE-SEM"; a figure caption interrupting the sentence). Both are verbatim on reading; neither belongs to a Major finding. Short quotations in the blocks behind Major findings were read against the text.

## 4. Consistency

Before the defence pass, verdict, severity and confidence agreed between blocks, synthesis table and claims.json. `claims.json` was rebuilt from the registry and blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | A row was dropped in typesetting; the refinement and calculation used Bi4 | largely | severity lowered, Major to Minor | Table I, p.2 (47 parameters); Table III, p.5 (Bi–Bi 3.123 Å); II.B, p.3 (30-atom cell). The structure claim (A-03) stands; restoring the row changes no conclusion |
| C-06 | No anomaly above 1 K is seen; the paper claims no superconductivity | partly | severity lowered, Major to Minor | III.C, p.5 ("we cannot exclude … residual flux"); III.D, p.5 (origin of the 0.78 K step unclear); abstract and IV say nothing on superconductivity, so no conclusion depends on it |
| C-07 | The paper says the drop "may" be extrinsic | partly | severity lowered, Major to Minor | Fig. 3 caption and III.C, p.5; a stated caveat that the abstract and IV do not contradict. The one unhedged word "extrinsic" needs a correction only |
| C-10 | The curve follows the data and its shape gives θD=107.5 K; only an amplitude or unit is off | partly | answered with evidence; kept Contradicted, Major | No passage states the atom number, amplitude or γ. The reply was added to the block and synthesis. Kept Major because the reported C/T scale or θD needs correcting, although abstract and IV do not use θD |
| D-04 | Fig. 5 caption and II.B say the Ca comparison is scalar-relativistic | yes | none | the abstract places the figure in the spin-orbit sentence; headline claim holding only in narrower form is Major |
| D-05 | II.B and III.E state openly that 4f is in the core, fixed by the measured susceptibility; "consistent with" is weak wording | yes | none; synthesis now credits the statement | the abstract omits the construction and the calculation cannot test inertness |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 rated Major although no conclusion changes | Minor; moved to section 4 of the synthesis | group_A.md, 06_synthesis.md, claims.json | A-05 | no |
| 2 | C-06, C-07 rated Major although the paper hedges and draws no conclusion | Minor; moved to section 4 | group_C.md, 06_synthesis.md, claims.json | C-06, C-07 | no |
| 3 | "Excellent agreement … does not stand" overstated: a pure scale error would leave θD | Reworded; reply and n=15 fit result added | group_C.md, 06_synthesis.md | C-10 | no |
| 4 | Main findings renumbered (two remain, I-1 and I-2); section 8 reordered | Edited | 06_synthesis.md | — | no |
| 5 | C-007 carried a non-record identifier; C-002 year note missing | Crossref DOI and notes added | citations.json | D-07, F-03 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (mentioned at D-07; the verdict rests on C-001); C-008 (A-08, Supported at Low confidence).
