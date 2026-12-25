# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error that changed its support, and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-010 (10 sources). Quotations for C-001 to C-004 and C-006 to C-009 were matched in the source text; those for C-005 and C-010 on the publisher pages, opened again in this phase. The record lookup gave 10 matches after the identifiers were aligned (title of C-006 and C-007 compared by hand against the arXiv page). Published papers read as preprints (C-001 to C-004, C-006, C-007, C-009) now carry the journal DOI, with the version read stated in the note; full_text means the relevant passages of the preprint were opened, not the version of record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, needed thickness | 1.3 µm | 1.29 µm | Φ0/(B l) = 2.07e-15/(2e-3 × 8e-7) | yes |
| E-04, period at 1.5 nm and 40 nm | 690 and 26 µm | 690 and 25.9 µm | Φ0/(B d) | yes |
| E-04, period read from Fig. 4 | 0.8 µm | 0.81 µm | same-sign peaks about 121 px apart, 400 nm bar 60 px | yes |
| E-04, thickness bound used | 15-28 nm, 37-69 µm | not applicable to these flakes | those d values come from thicker flakes; thin-flake London limit s + (t1+t2)/2 ≈ 22 nm gives 48 µm; halved for a second harmonic, 13-24 µm | corrected |
| B-06, thermal noise bound | S_I 1.1e-25 A²/Hz; 0.06 Hz; ratio 300 | 2.1e-25; 0.11 Hz; ratio 180 | 2 kB T × 4e²/h at 50 K; 3(γ²/2)(µ0/2πd)² S_I | no: factor 2 |
| B-06, assumption of that bound | upper bound | not a bound | it sets carrier current equal to e × group velocity; for Bogoliubov states the noise scales roughly as (current velocity / group velocity)², which can be large | no: removed |
| C-01, Fig. 3C slopes (45°) | linear to about 10 K | linear to about 20 K | 2→10 K 0.8, 10→20 K 0.65, 20→40 K 0.25 Hz/K | corrected |
| C-03, misses above 50 K | 75 K 8.5 vs 2.5; 81 K 6 vs 0; 43° 55 K 17.5 vs 26 | same within 0.5 Hz | read from a 220 dpi render | yes |
| E-05, stripe-current field | about 7 mG (13 without decay) | 6.7 and 12.6 mG | (µ0 J/2) exp(−2πz/l) | yes |
| E-05, map extrema | −27/+43 and −26/+16 mG | −28/+46 and −27/+18 mG | pixel sampling against the colour bar | yes |
| D-10, GL temperatures | 33 K, 65 K, critical near 37° | 33, 65 K, 36.9° | Tc(1 − abs(cos 2θ)/4K), K = 0.07 | yes |

## 3. Quotations

All 39 claim texts were matched against the pdftotext output: 37 exact, 2 as words only (C-01, D-07, where symbols do not extract; checked by hand against the layout text), none missing. Quotations of the paper inside the Critical and Major blocks were checked against the same text.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table; `claims.json` was built from the blocks. The synthesis header said citation verification "all" while `run.json` said "partial"; both now say "all".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | Nulls on single-flake boundaries, at 37° and above Tc exclude generic edge artefacts; angle and temperature trends match theory | in part; the size argument was wrong | size argument removed; claim text now the p. 4 sentence that says "topological"; verdict and severity kept: the nulls do not identify the excitation and no narrower form of a topological identification is shown. Reading the claim as merely "edge-localized excitations exist" would make it Partially Supported, Major | — |
| B-07 | Chirality follows from the d + id state (ref. 7) | yes: theory is not a measurement of handedness | none | — |
| C-04 | The full fit in the Supplement fixes εΔ | yes, in part | reasoning narrowed: noise need not be wholly independent of εΔ through edge velocity or width; verdict kept (no uncertainty, undisclosed model, unidentified source) | — |
| E-04 | Screening enlarges the magnetic thickness; a second harmonic halves the period | partly | both answered: at least a factor of 15 remains | — |
| F-01 | The paper presents an approach, not a validated measurement | yes: the approach needs an identified source and a test | none | — |
| C-01 | "Linear" is loose and the next sentence describes saturation | yes | range corrected to about 20 K; still short of 46 K; Major kept because the low-temperature regime underpins the gap | — |
| C-02 | Bogoliubov branches can propagate together and carry opposite currents | no | accepted: the "conflicts with the cited chiral state" argument removed; still untested | — |
| C-03 | The fit is good where the gap is extracted | yes | none; the misses affect the transition behaviour | — |
| D-06 | Two angles show nothing and theory predicts a window | yes (one device per angle) | none | — |
| D-07 | The Supplement calculation gives a flat gap | yes: not available, and fit values carry no uncertainty | none | — |
| D-08 | The trend matches Ginzburg-Landau theory | yes (D-10) | none; one device per angle | — |
| F-02 | It is an outlook statement, and theory makes it a candidate | yes | none; the narrower "candidate platform" stands | — |
| F-03 | Low-temperature and angle trends are reproduced | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 noise bound low by 2 and not valid for Bogoliubov edge states | bound and "about 300 times" removed; checklist P-14 now "not enough detail to tell" | group_B, 05_methods, 06_synthesis | B-06 | no |
| 2 | B-06 claim text (abstract) lacked "topological", which the block judged | replaced with the p. 4 sentence | registry, group_B, 06_synthesis | B-06 | no |
| 3 | E-04 applied thickness values from thicker flakes | thin-flake estimate and second-harmonic case added | group_E, 06_synthesis | E-04 | no |
| 4 | C-02 and I-4 said counter-propagation conflicts with the chiral state | removed | group_C, 06_synthesis | C-02 | no |
| 5 | C-04 said the slope is independent of the gap without qualification; onset of bending given as 10 K | qualified; about 20 K | group_C, 05_methods, 06_synthesis | C-01, C-04 | no |
| 6 | "GUM" named with no citation entry | removed | 05_methods | — | no |
| 7 | Journal papers identified only by preprint id; C-007 lacked its journal reference | DOIs and notes added | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed estimate or argument. No source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005, C-006, C-007, C-009 and C-010 were read as abstracts or short passages. The checklist's judgements marked "unverified judgement" (P-15 exponent, P-17) rest on no source.
