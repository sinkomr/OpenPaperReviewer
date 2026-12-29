# Verification log

Done in a fresh context: yes (a separate agent with the phase files and outputs, not the reasoning that produced them)
Web access: yes

## 1. Sources

Records of C-001 to C-006 were looked up with `verify_citations.py`: six matches (titles of C-001, C-004 and C-005 compared by hand). The recorded quotations of C-001 to C-005 were found in the preprint copies. C-001 and C-002, which Critical findings rest on, were re-read in the relevant passages; C-001 Figs. 1 and 3 were viewed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Shu et al., arXiv:2501.02743v2 | full_text | error | unsupported | patched: one-band (not two-band) description below 20 K, two-band above; verdicts on B-01, B-06, D-06, D-07 unchanged |
| C-006 | Bain and Berry, J. Chem. Educ. 85, 532 | metadata | could not open | none | kept as unverified; OpenAlex lists no open copy and the earlier web search found none |

Valid: C-002, C-003, C-004, C-005 (4 sources).

## 2. Numbers

Values read from figures were checked on 300 dpi renders of Figs. 1a, 2, 4c, S2, S3, S5, S7 and S11; they agree within reading error except where listed in section 6.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 sheet conductances | 940 S, 390 S; 2.4×10⁷, 1.0×10⁷ e²/h | same | 9.4×10⁶ S/cm × 10⁻⁴ cm = 940 S; /3.874×10⁻⁵ S = 2.43×10⁷; 390 S gives 1.01×10⁷ | yes |
| C-03 per layer | about 10³ e²/h | 0.9-2×10³ | 6.5 µm / 0.6 nm = 1.1×10⁴ layers | yes |
| C-03 bulk terms | −0.0058, −0.0062; 75 K 0.0043 − 0.0081 | same | 0.0104 − 9.4/580; 0.00052 − 3.9/580; 4.7/580 = 0.0081 | yes |
| C-04 ratios | 156%, 13 times | same | 0.0162/0.0104; 0.00672/0.00052 | yes |
| C-01 σxx·t | 9.6, 8.6, 9.9, 6.7, 6.0; factor 1.65 | same (1.64) | read values × t | yes |
| C-02 σxy·t and exponents | 4.0 to 0.30; −1.2, −1.1, −1.7, −2.5 | same | logarithmic ratios of neighbouring points | yes |
| C-02 prediction at 280 µm | 0.0077, factor 2.3 | same | 0.00052 + 3.9 (1/280 − 1/580) | yes |
| C-05 slopes | 9.4, 3.9 set by the 6.5-µm point | 9.40, 3.89; 8.8, 3.5 without it | least squares through the origin in (1/t − 1/580) | values yes; "one point" no |
| B-05 intrinsic scale | 646 Ω⁻¹cm⁻¹; ratio about 1000 | 645; 930 | 3.87×10⁻⁵ S / 6×10⁻⁸ cm; 6×10⁵/646 | yes |
| I-2 mobility | 530 cm²/(V·s) | 525 | 0.42/8 T | yes |
| B-04 ratio to 370 µm | about 17 | about 19.5 | 0.42 / (1.33/62) | no, corrected |
| B-08 range | 25-40% | 20-37%; a few per cent at 580 µm | Figs. S2c, S3c, S5 | no, corrected |
| E-01 range within ±0.05 eV | −100 to +15 | about −120 to +100 | Fig. 4c | no, corrected |
| D-09 µeff | 7.57-7.88 µB | same | 2.828 √C for the five values of C | yes |

## 3. Quotations

All claim texts were matched by `build_claims.py --paper`: 31 exact, 4 not found (B-06, C-04, C-05, D-03). The four were compared by hand and are verbatim; line-break hyphens and symbols defeat the match. Page locations were wrong for many claims (the Results text runs over pages 2 and 3, not 3 and 4) and were corrected.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis tables and `claims.json`. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Curve shape, Hall angle and the 2 K match with M show an anomalous part | partly | answered with evidence: an M-linked part is plausible but not separated | — |
| B-05 | Nominal σ may overstate the true value; the origin meant is at the surface; microscopic origin is left open | partly | answered: at bulk-like σxx the gap is still tens of times; abstract and conclusion still assert the origin | — |
| B-06 | The claim excludes only a simple Drude form; the thinnest sample has no resonant peak | yes, in B-06 | none | — |
| C-02 | "Approximately", and the trend is visible on logarithmic axes | yes | none | — |
| C-03 | "Surface" is a phenomenological term and could be a near-surface layer; microscopic origin open (p. 3) | no | answered with evidence: a 1-µm layer would need ρ about 0.11 µΩ cm; σxx·t falls with t | — |
| C-04 | Eq. S4 holds for any reference; the text does not claim an ideal bulk limit (p. 2) | no | answered: slopes do not need the label, but no measured bulk term remains | — |
| C-05 | The slopes are just the fitted numbers with stated errors | yes | wording on which points fix them corrected | — |
| D-02 | Three thin and two thick pieces agree among themselves in several observables, with Tm unchanged | yes: the two groups are accepted, a thickness cause is not | none | — |
| D-06 | No magnetization curve at 20 K has the shape of σxy; the 2 K likeness is stated | yes | none | — |
| D-07 | The steep low-field rise and large angle are unlike a usual ferromagnet | yes: ordinary multiband Hall effect is not excluded | none | — |
| E-03 | Bulk intrinsic value is too small, so the source is elsewhere | yes | none | — |
| F-01 | A large thickness-dependent effect is a platform in itself | yes, in the strongest reading | none | — |

No severity or verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [17] said to use two-band fits below the ordering temperature | One band below 20 K, two above; its paramagnetic sign change now mentioned | group_B, ref_17, synthesis, citations | B-01, B-06 | no |
| 2 | Page locations off by one for many claims | Corrected | registry, group_B to E, extraction | B, C, D, E | no |
| 3 | Factor against the 370-µm crystal given as 17 | About 19 | group_B | B-04 | no |
| 4 | σxx field change given as 25-40% | 20-37% in several samples, a few per cent at 580 µm | group_B, synthesis | B-08 | no |
| 5 | Slopes said to be set almost entirely by the 6.5-µm point | Set by the two thinnest; refit values added | group_C, methods | C-02, C-05 | no |
| 6 | Range of calculated σxy near E_F too narrow | About −120 to +100 Ω⁻¹cm⁻¹ | group_E, extraction | E-01 | no |
| 7 | Inset photograph of Fig. 1(a) matching that of Ref. [17] had not been noticed | Added with a side-by-side figure; no inference about how it arose | synthesis, group_A, methods, ref_17, figures | A-04 (note only) | no |
| 8 | Authors' likely replies on C-03, C-04, B-05, B-01 not addressed | Answers added | group_B, group_C, synthesis | those four | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the wrong statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (size of core diamagnetism), used as a marked recollection in D-09 and in main problem I-5. Neither verdict depends on it.

All opened sources are preprints. The identity of the two photographs was judged by eye from 600 dpi renders; a person should confirm it before the review is released.
