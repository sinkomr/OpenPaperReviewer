# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened among those a Major finding or a Contradicted verdict rests on.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Lakes 2001 | metadata | could not open | — | kept unverified; no verdict against the paper rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records of all seven entries match the DOI lookup. C-001, C-002, C-003 and C-004 were reopened in this phase (C-001 and C-002 through a page-fetch tool); C-005 and C-006 rest only on Minor findings, and their recorded quotations were compared with the statements attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-03 | −115°, −132°, +74° | same | Fig. 4g re-rendered at 300 and 900 dpi | yes |
| I-3, D-01 | 5–9 times less | 4.9–8.8 | 74/15 = 4.9; 132/15 = 8.8; 45/6.3 = 7.1; 49/6.3 = 7.8 | yes |
| D-01 | Δk ≈ 460 and 52 rad/m | 461, 52 | 2 × 132° (4.61 rad)/0.01 m; 2 × 15°/0.01 m | yes |
| I-5, E-03 | 36, 74, 37, 15° | same | Figs. 4a, 4g, 4b, 4h at 12 kHz; 4b at 2.0 mm: 19 + (0.4/0.6) × 18 = 31° | yes |
| E-02 | values differ by up to about 2× | about 25% at matched pitch | Fig. 4b interpolated: 16, 39, 57, 66° against 21, 36, 49, 65° | no, corrected |
| E-05 | Fig. 3f splitting 0.14 to 0.54 to 0.37 kHz | same | Fig. 3f read curve by curve | yes |
| I-2, C-06 | output about 40°, input about 6° | 42°, 6° | atan(10/11); atan(3/30), Fig. S4 at 20 kHz | yes |
| B-03 | dot near x = −6 nm, stated Δx = −12.7 nm | −6, +28 nm | Fig. S2e pixel position | yes |
| B-04 | c_T = 27.9 m/s, λ = 1.39 mm | 27.9, 1.39 | sqrt(2.4e6/(2 × 1.499 × 1030)); c_T/20 kHz | yes |
| D-07 | Fig. 3g plotted from about 0.85 mm | about 0.45 mm | axis pixel scale | no, corrected |

Fig. 2e (27–54° and 27–74° at 16 kHz) and Fig. 3e (±6.3°) agree with the review.

## 3. Quotations

All 34 claim texts were matched against the paper text: 32 exact. C-01 (a dash) and E-02 (a word hyphenated across a line break) were checked by hand and are verbatim. The p. 16 wording quoted in I-1 and C-03 was compared and agrees.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for E-02 and E-05, the only claims changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Lakes' concept is a matrix with stiff chiral inclusions, which is what was built | yes: no micropolar description or continuum limit is tested | none | — |
| C-01 | p. 8 says the output is unstable above 16 kHz | partly: the conclusion still says 2–20 kHz | none | — |
| C-03 | p. 16 limits >90° to tall samples at certain frequencies | yes, I-1 | none: the abstract's wording still has to be narrowed | — |
| C-06 | the S4 caption reports instability at 20 kHz | in the block, not in I-2 | answered with evidence: added to I-2; p. 8 and the conclusion ignore the reservation, and 12–18 kHz has no control | — |
| D-01 | sign reversal with handedness shows a chiral origin, and p. 12 states the shortfall | yes: sign is accepted, magnitude is not explained | none | — |
| D-05 | imperfections are plausible and one was simulated | yes | none | — |
| E-02 | simulated pitches bracket the measured ones | no: the 2× compared unmatched pitches | verdict lowered to Partially Supported; severity lowered to Minor | Fig. 4b against Fig. 4a, p. 14: interpolated values agree within about 25% from 1.4 to 4.2 mm, so the trend and size of the pitch dependence stand there |
| E-03 | the panels may use different batches or model settings | yes: none is stated, and simulations are deterministic | none | — |
| E-05 | the simulations at matched pitch do rise with diameter | no | severity lowered to Minor; verdict kept, since the Fig. 3f comparison is inconsistent | Fig. 4e, p. 14, and the p. 16 sentence citing it: the diameter trend survives without Fig. 3f |
| E-07 | height, diameter and handedness trends are shown | yes: magnitude is not reproducible between series | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 compared simulations and data at different pitches | interpolated comparison; new verdict, severity, confidence and summary | group_E, 06_synthesis, claims.json | E-02 | yes: Contradicted/Major/High to Partially Supported/Minor/Medium |
| 2 | E-05 severity ignored Fig. 4e | severity lowered; Fig. 4j against 4d mismatch (3–7°) added | group_E, 06_synthesis, claims.json | E-05 | severity only: Major to Minor |
| 3 | I-5 grouped E-02 and E-05 as Major | I-5 now covers E-03 and E-07; E-02 and E-05 moved to minor points | 06_synthesis | — | no |
| 4 | I-2 and the summary omitted the instability stated in the S4 caption | added | 06_synthesis | C-06 | no |
| 5 | Fig. 3g range given as from 0.85 mm | about 0.45 mm; no crossing still visible | group_D, 00_extraction | D-07 | no |
| 6 | E-03 gave no matched-pitch simulated value | 31° at 2.0 mm added | group_E, 06_synthesis | E-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Lakes 2001), the attribution of the composite concept in A-02.
