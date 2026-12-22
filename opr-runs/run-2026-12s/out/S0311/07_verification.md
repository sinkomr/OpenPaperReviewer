# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013, C-014, C-015 (13 sources).

- Records: `verify_citations.py` gave 13 matches on the first run; a re-run after the edits had one lookup fail on the registry's side, with no mismatch.
- Abstracts re-read at OpenAlex: C-001, C-002, C-004, C-005, C-006, C-007, C-010, C-011, C-012. Each supports the statement attached to it.
- Full texts from the run: C-008 (with Fig. 6c re-read), C-013, C-014, C-015. C-014's quotation was checked by hand because of its two-column layout.
- C-011 (Ref. 6) was upgraded from abstract to full text: its author manuscript at OSTI opened. It gives 3500 W/mK for isotopically pure diamond. This was not an error in the earlier text, which said only that the abstract gave no value.
- Ref. 27's full text was still not reached. No statement rests on what it says beyond its abstract.
- No C-003 or C-009 exists, and no file refers to either.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-05; C-008 Fig. 6(c), 0.07% 13C, 300 K | about 2960 | about 2970 (reading ±50) | 600 dpi render; log axes: 3000 tick at row 440, 1000 at row 858; 3+4-phonon curve at the 300 K column at row 443.5; 3000·10^(−3.5/877) | yes |
| same figure | — | 3-phonon and 3+4-phonon curves coincide at 300 K | same render and the source's text | used in correction 2 |
| C-03 | about 3000–3100 at zero 13C | 3080 | 2970 × (3550/3430), from the paper's Callaway curve | yes |
| C-03 | gap 400; 3350 is 150 short | 400; 150 | 3500 − 3100; 3500 − 3350 | yes |
| Fig. 4 bar; Fig. 3b values | ±250; 2800–3160 | same | pixel positions against the axis ticks | yes |
| C-07 | 1.5×10^18 cm^-3, about 9 ppm | 1.54×10^18; 8.7 ppm | (1/31 − 1/35)/2.4×10^-21; ÷1.76×10^23 | yes |
| C-07 range | 0.5–2.7×10^18 | 0.53 and 2.72×10^18 | same with κ = 33.5 and 28.5 W cm^-1 K^-1 | yes |
| C-07 coefficient | 2.4×10^-21 n_V cm K/W at 320 K | same | abstract of C-006 | yes; its assumptions also neglect displaced atoms (correction 4) |
| A-06 | 2.4 ppm; substrate about 1.1% | 2.3 ppm; 1.14% | 4×10^17 and 2×10^21 ÷ 1.76×10^23 | yes |
| B-04 | 10.6 µm; 15.3 µm at 2.4 MHz; about 1% | 10.6; 15.3; 0.9% | sqrt(κ/(πCf)); 0.086 × exp(−34/15.3) | yes |
| C-06 | about 170 times lower | 167 | 0.04/0.00024 | yes |
| C-01 | 30–40% above natural | 29–41% | 3100/2400; 3100/2200 | yes |

## 3. Quotations

All 31 claim texts were matched against the paper's text: 29 exactly, C-02 as words only (superscript 12C), B-01 not found (line-break hyphen in "four-probe"). Both were read in the text and are verbatim. Locations were compared with the PDF page holding each quotation; several in groups B and C were one page high (correction 5).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Unsupported, Critical) | The whole bar (2850–3350) is below 3500, which Ref. 6 does give, and below the paper's Callaway curve; the claim says only "may". | partly | answered with evidence: most Fig. 4 literature samples at 0.03–0.1% 13C also lie below that curve, so the shortfall is not specific to extreme purity; the bar is undefined. Kept | — |
| C-07 (Unsupported, Critical) | Worded as "may" and "plausible"; the paper says SIMS does not quantify vacancies; vacancies are known strong scatterers. | yes, in C-07 and I-1 | none. The caveat is not carried through: the Summary builds a recommendation on it, and it depends on C-05 | — |
| C-03 (Partially Supported, Major) | Literally true: 3100 and the whole bar are below 3500, and Ref. 6 and the Callaway curve support that level. | partly | answered with evidence: Ref. 6 opened; the bar's content is unstated, typical TDTR uncertainty is about ±8% [C-013], and predictions range from about 3000 to 3550. Kept; a narrower form stands, so Major | — |
| C-10 (Unsupported, Major) | A cautious design recommendation following from C-07. | yes, in C-10 | none. It is the Summary's closing conclusion and survives only as "vacancies are worth checking" | — |

Severities re-rated on the rubric's tests: no change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The paper's source for ~3500 was left unchecked although openly available | Ref. 6 opened and reported (3500; measured 3300; its Fig. 2d point near 3300) | ref_6, group_C, synthesis, methods, citations.json | C-03, C-05 | no |
| 2 | Four-phonon scattering was listed as an unexcluded explanation, though in C-008 it hardly changes diamond at 300 K | Removed as an alternative; the difference between predictions is no longer attributed to it | group_C, synthesis, methods | C-05 | no |
| 3 | C-05 said a prediction near 3000 leaves nothing to explain, without saying it falls below enriched-crystal data; the authors' best reply was not addressed | Both added | group_C, synthesis | C-05 | no |
| 4 | Only one direction of bias in the vacancy coefficient was given | Added that neglect of displaced atoms acts the other way | group_C | C-07 | no |
| 5 | Page numbers one high for several claims | Corrected | registry, group_B, group_C, extraction, methods, checklist, ref_17, ref_21 | B-01–B-03, B-08–B-11, C-03–C-05 | no |
| 6 | Fig. 4 literature samples described as 0.04% 13C or above; one point is near 0.03% | Corrected | group_A, group_C, extraction | A-07, C-02 | no |
| 7 | Methods said the caption did not explain the green line; it attributes it to Ref. 27 | Corrected | methods | C-03 | no |
| 8 | Wrong initials for Ravichandran | N. K. | checklist | — | no |
| 9 | "About the size of the uncertainty" overstated how small the 400 gap is against ±250 | "Not much larger than the plotted uncertainty" | synthesis | C-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts only (see `citations.json`). Recalled values that are not citations (typical vacancy content of CVD diamond; typical metal–diamond interface conductance) stay marked as recalled.
