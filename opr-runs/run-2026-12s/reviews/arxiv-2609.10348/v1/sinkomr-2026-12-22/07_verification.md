# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Möhr-Vorobeva et al. 2011 | metadata | could not open | none | kept as unverified; B-07 stays Cannot Evaluate |
| C-013 | Holy et al. 1977 | metadata | could not open | none | kept as unverified; D-01 already says so |
| C-014 | Sugai et al. 1980 | metadata | could not open | none | kept as unverified; D-01, F-02 already say so |
| C-015 | Hedayat et al. 2021 | metadata | could not open | none | entry added in verification; no verdict rests on it |
| C-016 | Bayliss and Liang 1985 | metadata | could not open | none | entry added in verification; no verdict rests on it |
| C-017 | Buslaps et al. 1993 | metadata | could not open | none | entry added in verification; no verdict rests on it |

Valid: C-001, C-003 to C-012 (11 sources). Records of all entries matched on lookup. Every stored quotation of these 11 was matched mechanically against the downloaded text. Statements attached to C-003, C-005, C-006, C-007 and C-012 were also re-read in the text. The stored quotations of C-003 and C-012 were replaced by more informative passages from the same texts.

## 2. Numbers

Figure values were re-read from the vector paths with scripts written or rerun in this phase.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-2: Fig. 5(b) against 5(c) | within 0.006 of peak at 20 points | largest difference 0.33 pt of 58 pt full scale | marker centres, 0.33/58 = 0.0057 | yes |
| E-04: A1 at 1.477 and 1.448 eV | 85% and 93% of maximum | 85%, 93% | 5.71/6.75; 6.28/6.75 | yes |
| E-04: A0, A2 at 1.477 eV | 80%, 52% | 80%, 56–57% | A2: 2.05/3.62 (marker centre) | no for A2; corrected |
| C-01: Fig. 4(d) curve crossing | 1.63 eV | 1.63 eV | interpolated difference of the two curves | yes |
| C-01, A-04: Fig. 1(b) maxima | 1.51, 1.575, 1.66 eV | 1.50, about 1.56–1.59, about 1.63–1.66 eV | flat tops | yes |
| C-01: (dR/dE)/R of the 10 K curve | 0.11, 0.09, 0.04 per eV | 0.108, 0.089, 0.043 | differences of R over 0.05 eV | yes |
| C-01, I-4: sign change predicted by the 10 K model | none in the window | none below about 1.57 eV | maximum lies just inside the window | wording corrected |
| E-03, E-09, I-1: A1g at 800/811/823/834 nm, 800 nm pulse (10^-4) | 0.09 / 0.23 / 0.44 / 0.47 | 0.10 / 0.18 / 0.41 / 0.45 | matrix pencil, orders 10–14, from 0.35 ps | yes (pattern; values within 0.05) |
| Same, 835 nm pulse | 0.40 / 0.50 / 0.31 / 0.19 | 0.31 / 0.43 / 0.28 / 0.17 | same; amplitudes referred to 0.35 ps, the review's to 0 ps (factor about 1.14) | yes (pattern) |
| Robustness of the A1g reanalysis | factor up to about 5 | 2 to 6, depending on probe wavelength | Hann-windowed Fourier amplitude over 0.35–3, 0.35–4.9, 1–4.9 and 0.5–2.5 ps gives the same ordering; 7–9 THz floor at least 7 times below the weakest peak used | yes |
| Trace support for the fit | — | about 200 path points per ps, 6 THz period 0.16 ps | point count of the Fig. S4(b) paths | adequate |
| Topic 1: AM intensity ratio 845/800 nm | about 5 against 4.6 | 5.0 against 4.6 | (2.96/1.32)^2; Fig. 5(b) 0.97/0.21 | yes (a free-frequency fit gives a lower ratio, about 3; AM and ZFP1 are not separated there) |
| B-02 | 25 nm, 47 meV | 25 nm, 47 meV | 1239.84/800 − 1239.84/825 | yes |
| A-02 | 7.8 mW, 8–80 K | 7.8 mW, 8–83 K | 3.45 µJ/cm2 × π(30 µm)^2 × 80 MHz; P/(πκa) | yes |
| D-02 | ratio about 5 | 4.8 | 0.22 e^-0.7 / (6.9 e^-5.7) | yes |
| F-02 | 0.07–0.15 THz | 0.07, 0.11, 0.14 THz | differences | yes |

## 3. Quotations

All 33 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 29 exact, 4 as words only (B-01, C-01, C-03, F-01), none missing. The four were compared by eye; they differ only in symbols and line breaks. Short quotations from the paper in the scrutiny blocks and synthesis were spot-checked against the same text.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before corrections. `claims.json` was built from the registry and blocks. Some blocks list a claim as blocked by another although they also give independent grounds (E-06, E-09); this was left as is.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-09 (Critical) | Tuned pulses change the pump too; Fig. S4 was meant for the initial response; A1g and AM still differ within each pulse; the wording is only "suggesting" | partly | answered with evidence in the block (common pump factor cannot reverse a probe trend; analysis starts after overlap; filtering depends on mode frequency); Critical kept, since no narrower coupling claim is established | — |
| E-03 | The profiles differ plainly in Fig. 5, and the A1g/AM ratio is not constant within any pulse | partly | answered in the block; Partially Supported, Major kept | — |
| E-01, E-08 | ZFP1 and AM couple alike, so normalised profiles coincide | yes (independent windows with a 40% background would not agree to 0.6%) | none | — |
| C-01 | "Can be explained" is a possibility; own ellipsometry peaks near 1.50 eV; the crossing repeats with tuned pulses (Fig. S4c) | yes, in C-01 strongest reading | none; headline rule gives Major | — |
| E-04 | "Nearly the same energy" means the carrier zero near 1.51 eV | partly | reply added to the block; Contradicted and Major kept; confidence High to Medium | — |
| E-05 | A1g coupling to the 1.5 eV transition is standard | yes | none | — |
| E-06 | "Suggests" is hedged; the AM profile does not follow the derivative shape | yes (width or strength modulation; pulse dependence) | none | — |
| F-01 (Contradicted, Minor) | "Barely observable" describes the oscillation, which is nearly invisible in the FFT at 140 K; the decrease holds | no | verdict lowered to Partially Supported, confidence Medium; severity unchanged | SM Figs. S2(a), S3(a,b): both amplitudes fall and the 3.46 THz oscillation is damped at 3.8 ps^-1; only the fitted amplitude stays at half |

Severities of the Major findings were re-rated on the rubric's tests. None changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 judged Contradicted although the stated trend holds and "barely observable" holds in part | Partially Supported, Medium | group_F, synthesis, claims.json | F-01 | yes |
| 2 | E-04 did not state the authors' reply; confidence High for a reading experts might weigh differently | reply added, Medium | group_E, synthesis, claims.json | E-04 | confidence only |
| 3 | A2 at 1.477 eV given as 52% of maximum | about 56% | group_E | E-04 | no |
| 4 | "No sign change in the window" for the 10 K model | none below about 1.57 eV | group_C, synthesis | C-01 | no |
| 5 | A2 zero crossing 1.515 eV; spread 0.015 eV | 1.52 eV; about 0.02 eV | group_B, synthesis | B-05 | no |
| 6 | A1g reanalysis rested on one fit model | second method and the AM comparison added | group_E, synthesis | E-03, E-09 | no |
| 7 | Refs. 22, 24, 25 named but missing from the citations table | C-015 to C-017 added as unverified | citations.json, synthesis | A-05, D-03 | no |
| 8 | Thin stored quotations for C-003 and C-012; citation without a name in synthesis section 6 | replaced; name added | citations.json, synthesis | E-03, E-05, E-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (B-07, Cannot Evaluate: the 800 nm comparison); C-013 and C-014 (the ZFP2 assignment in D-01 and the Raman comparison in F-02); C-015 (the earlier-resolution comparison in D-03); C-016 and C-017 (cited by the paper for the transition assignment; A-05 rests on C-006). No Contradicted verdict or Critical severity rests on an unverified source.
