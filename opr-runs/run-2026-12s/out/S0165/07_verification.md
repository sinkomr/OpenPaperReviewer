# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Markowitsch et al. 2004 | metadata | could not open | none | stays unverified; B-04 stays Cannot Evaluate |
| C-007 | Li et al. 1996 | abstract | could not open (full text) | none | stays unverified; B-05 stays Cannot Evaluate |
| C-015 | Cava et al. 1988 | metadata | could not open | none | stays unverified; B-01 stays Cannot Evaluate |

Valid: C-001, C-003 to C-006, C-008 to C-014, C-016, C-017 (14 sources). Records matched by identifier for all but C-014, whose arXiv lookup timed out twice; its authors, title and abstract quotation were read from the downloaded abstract page. Full-text quotations of C-001, C-006 and C-017 and abstract quotations of the others with abstract access were matched against the source (C-012 differs from the database abstract only in formula markup).

## 2. Numbers

Figure values were re-read from the embedded images (soft mask composited on white).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-11, I-1 (15 nm) | Rn = 37.61 + 0.249(−ΔT0.5), r = 0.995 | 37.61, 0.250, 0.995 | least squares, ten points of Figs. 3c–d | yes |
| C-04, F-06, I-1 (wavelength) | 0.0147 Ω/K through origin, r = 0.997 | 0.0145 through origin, 0.0147 free fit, r = 0.995 | seven points of Figs. 2c–d | no, corrected |
| D-11, I-1 (300 nm) | 37 K offset for the 48 K curve; dark slope 0.013 Ω/K | 37 K; 0.012 Ω/K over all curves, r = 0.98 | 85.1 − 48; R(90 K) against midpoint, Fig. 2e | yes, basis restated |
| D-10 | drops of 12.9 and 6.2 K | same | 87.0 − 74.1; 82.1 − 75.9 | yes |
| F-04 | 0.91 W over 1.09 cm2 | same | π(0.59 cm)² × 0.833 W/cm2 | yes |
| D-04 | 4.8% and 16% power steps | 4.9% and 16% | 181.4/172.9; 181.4/155.9 | yes (rounding) |
| C-06 | 1.38 eV | 1.378 eV | 1239.8/900 | yes |
| D-01, D-04 (Fig. 2e) | 48 K curve presumed 833 mW/cm2; Fig. 2f mis-assigned | curve colours give 241.8; all 14 R(90 K) values agree with Fig. 2f | colour of each curve against the colour bar, dark red = 0 | no, corrected |
| E-03 (Fig. 4a) | peak 80 K contradicts the claim | curve reaches half of 1.68 Ω near 80 K | Fig. 4a black curve | no, corrected |

## 3. Quotations

All 48 claim texts were matched against the paper's text by `build_claims.py`: 43 exact, 3 as words only (C-03, E-05, F-06), 2 not found by the script (A-06, A-10). The five were compared by hand with a second text extraction; they differ only in line-break hyphenation, symbols or page layout. Other quotations in the synthesis were not separately matched.

## 4. Consistency

`claims.json` was rebuilt from the registry and the scrutiny blocks. The synthesis table was updated for D-01, D-12 and E-03. No other difference was found by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-11, F-05 | Heating would lower Tc steadily with power, yet it recovers; ramp tests exclude thermometry error | yes (D-11, C-02) | none | — |
| F-03 | The discussion is hedged and calls the origin unclear | yes (F-03: the abstract states the attribution) | none | — |
| F-02, F-01 | Stated as presumable or likely | yes; the abstract carries them unhedged | none | — |
| F-04, F-06, C-05 | Fast relaxation; inverse Rn–Tc trend expected from quasiparticles | yes | none | — |
| C-02 | Ramp-rate controls (Fig. S5) | yes (steady offset is not tested) | none | — |
| F-07 | Significance follows from the findings | yes | none | — |
| A-10 | Films of 15–300 nm were prepared (p. 3) | yes (only two have data) | none | — |
| D-13 | A substrate effect would be larger in the thinner film | no | answered in D-13 (a thinner film can absorb and warm less) | — |
| D-14 | The maxima differ in the plotted data | yes (grids differ) | none | — |
| D-04, D-12, D-01 | Fig. 2g shows the values | yes, restated on the panel conflict | see corrections | — |
| E-06 | Offered as likely; penetration depth from ref. 21 | yes (no dark 9 T curve) | none | — |
| B-03 | A motivating remark in the introduction | yes (it underlies the oxygen mechanism) | none | — |
| E-03 | The statement refers to the curve in Fig. 4a | no | verdict raised to Supported, severity removed | p. 8, Fig. 4a: the derivative peak is at that curve's midpoint; the run-to-run mismatch with Fig. 2g stays under D-04 |

C-017 reports about 1.5 K of heating, far less than the offsets inferred here; it shows only that heating occurs. I-1 rests on the paper's own data.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2f was said to be mis-assigned and not to fit Fig. 2e | Figs. 2e–f agree by curve colour; the conflict is between them and Fig. 2g | 00, 03 (D), 05, 06 | D-01, D-04, D-11, D-12, D-14 | D-01 Contradicted to Partially Supported (High to Medium; Major kept). D-12 Supported to Partially Supported, Major |
| 2 | E-03 judged a claim about Fig. 4a against Fig. 2g | Judged on Fig. 4a | 03 (E), 05, 06 | E-03 | Contradicted, Major to Supported |
| 3 | Wavelength fit r and slope | 0.0145 Ω/K, r = 0.995 | 03 (C, F), 05, 06 | C-04, F-06 | no |
| 4 | 300 nm slope attributed to the dark curve of Fig. 1f or Fig. 2e | Slope of about 0.012 Ω/K over all Fig. 2e curves | 05, 06 | D-11 | no |
| 5 | C-017 described as a film | It is a YBCO-based superlattice | 01, 03, 05, 06 | C-02, D-11, F-04 | no |

Severity changes: E-03 Major to none (passage above); D-12 none to Major (both films share a low point at 155.9 mW/cm2 and a recovery, but the shared two-dome shape depends on which panel's labels are right).

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (B-04), C-007 (B-05; E-06 cites it for the penetration depth only as the paper's source), C-015 (B-01). No Critical finding or Contradicted verdict rests on them.
