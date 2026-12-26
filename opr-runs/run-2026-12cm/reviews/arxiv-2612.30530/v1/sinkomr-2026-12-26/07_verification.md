# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Lemesh, Büttner, Beach, Phys. Rev. B 95 (2017), ref. [35] | abstract | could not open (full text) | — | stays unverified; the synthesis says [35] could not be judged, and no finding rests on it |
| C-014 | Publisher Correction to ref. [11], Nat. Nanotechnol. (2020) | metadata | could not open | — | entry added; cited only as a notice; unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013 (12 sources).

Record lookup: C-001 to C-013 all match on first author, year and title; the only notice is the publisher correction on C-012. Quotations of C-001 to C-006, C-008 and C-012 were matched against the downloaded copies; those of C-007, C-009, C-010, C-011 and C-013 against abstracts fetched again from OpenAlex. The statements attached to C-001 (0.69 and 0.73), C-002 (random crystallites; a 30° rotation reverses the sixfold phase), C-004 (aperture, multiplane recording) were also read in the copies. C-002 does not itself state that two such grains add in the twelvefold term; the C-05 block now gives that as arithmetic.

## 2. Numbers

The map readout was repeated with new code on the images extracted by `pdfimages`, with axes and colour bars taken from the tick pixels and a hatched-region outline traced independently (619 grid points).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, I-2: r(F6, Kerr), r(C6+C12, Kerr) | 0.25, 0.48 | 0.24, 0.48 | Pearson r on the grid | yes |
| D-07: field shift within ±5 µT | 0.15-0.32; 0.34-0.56 | 0.16-0.30; 0.32-0.54 | shifts of up to two grid steps | yes, within readout error |
| D-07: with temperature shift | 0.42, 0.56 | 0.43, 0.54 | shifts up to 3 °C | yes |
| D-07: profile r (field; temperature) | F6 0.61, 0.21; C6+C12 0.63, 0.75 | 0.59, 0.20; 0.63, 0.73 | means along one axis | yes |
| D-07: r outside hatched region | 0.25, 0.34 | 0.16, 0.27 | wider hatched outline | no; now given as a range |
| D-06: RMS difference (F6, C6+C12), bias, Kerr sd | 0.061, 0.111, +0.097, 0.053 | 0.061, 0.116, +0.100, 0.054 | estimates from Fig. 5 minus Fig. 2a | yes |
| 05: calibration reproduces Fig. 5 | residual 0.008, 0.002; r 0.95, 0.99 | 0.008, 0.002; 0.98, 0.99 | the two printed equations applied to Figs. 4b, 2b | yes |
| C-05: mean C12, positive and negative field | 0.055, 0.066 | 0.056, 0.065 | Fig. 4b minus 4a, abs(B) ≥ 15 µT | yes |
| C-05: C12 > C6 fraction | 32%, 60% | 32%, 60% | — | yes |
| C-05: C12 at highest points | 0.107 v. 0.081 | 0.107 v. 0.084; top 5: 0.097 v. 0.093; top 10: 0.089 v. 0.088 | ranked by C6+C12 per side | only at the single highest points; corrected |
| C-04: C6 maxima and means | 0.14, 0.12; 0.056, 0.070 | 0.14, 0.12; 0.056, 0.071 | — | yes |
| B-09, I-1: F6 stripe, lobes | 0.17 ± 0.04, 0.20 ± 0.05 | 0.17 ± 0.04, 0.20 ± 0.05 | mean ± sd over points | yes |
| B-09, D-07: C6+C12 stripe, lobes | 0.097 ± 0.027, 0.137 ± 0.031 | 0.102 ± 0.028, 0.137 ± 0.031 | same | yes; now 0.10 |
| B-09: "overlap heavily" | — | 0.72 (F6), 0.80 (C6+C12) | probability that a lobe point exceeds a stripe point | overstated; reworded |
| D-08, D-09: stripe and lobe estimates | F6 0.50, 0.53; C6+C12 0.57; Kerr 0.45, 0.57 | 0.50, 0.53; 0.58; 0.46, 0.57 | means | yes |
| D-09: range of Kerr values | 0.45-0.60 | 0.40-0.60 | 2nd to 98th percentile | no; corrected |
| D-02: F6 baseline to order | 0.515 | 0.515 | 0.1289 + 0.91 × √0.18 | yes |
| D-02: C6+C12 of lowest reference | 0.075 | 0.0745 | exp((0.54 − 0.9978)/0.1763) | yes |
| C-01, I-1: grain suppression | N = 2500, 400, 25; 0.02, 0.05, 0.2 | same | N = (1 mm / d)²; 1/√N | arithmetic yes; meaning is an rms residual, wording corrected |
| C-03: amplitudes at -30 µT, 43 °C | C6 0.54 v. 0.10 | C6 0.54 v. 0.10; C12 0.14 v. 0.07 | Fig. 3a against Figs. 4a, 4b | yes |
| A-04: ring angle and distance | 0.06-0.09 rad, 8-12 mm (7.8 µm period) | 0.04-0.06 rad, 12-18 mm (12 µm) | 200 px × 3.45 µm = 0.69 mm; λ/period; distance = radius/angle | no: 200 px was paired with the Fig. 1a period, against the paper's own 200 px to 12 µm; corrected |
| B-02: row period of Fig. 1a | 7.8 µm | 7.9 µm | Fourier peak, 155 px = 200 µm | yes |
| B-07: F6 at -30 µT, 43 °C | 0.17 | 0.16 | Fig. 2b | yes |
| B-08: bars of Fig. 3b | C1 0.58, C9 0.45, C10 0.46 | same by eye | — | yes |

The pixel size (3.45 µm) and laser wavelength in the geometry estimate are assumptions, not checked against any source.

Logic of the orientation-averaging argument: an incoherent sum of N randomly oriented grains leaves a residual of rms 1/√N per harmonic, not zero. The residual scales with the single-grain amplitude, so at fixed N it still follows local order, with a relative scatter of about one half per frame. F6 is a ratio, so a suppression common to all orders cancels; it degrades only through terms that do not average down (camera noise, illumination). The claim that sixfold harmonics are "removed" and that F6 therefore goes to its baseline was overstated. Speckle from coherent illumination is outside the incoherent-sum estimate.

## 3. Quotations

All 36 claim texts were matched against the text extraction: 34 exactly; B-09 and D-02 differ only by line-end hyphenation ("non-topological", "bond-orientational") and were checked by hand. Other quoted strings in the registry, scrutiny blocks, methods and synthesis were matched mechanically; the only non-matches are a coverage-table abbreviation, a figure label ("stripe domain state") and a regex artefact.

## 4. Consistency

`claims.json` was built from the registry and blocks after the changes; the synthesis appendix was edited to match. The validator reports no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | a lens is stated to be optional and only matches ring to sensor | yes | geometry estimate recomputed; verdict and severity kept | — |
| B-09 | Fig. 3 shows the two states differ; group means differ in the maps | partly | overlap quantified; kept | — |
| C-01 | the paper names the multigrain problem and uses higher harmonics (pp. 5-6, S3) | partly | answered: higher harmonics average down too; residual wording added; kept | — |
| C-02 | "several orientations" means a few; F6 is a ratio | no | verdict lowered to Partially Supported, confidence Medium; severity kept (the choice of F6 and D-08 lean on it) | Results p. 6 and S3: for a few grains F6 retains the sixfold family |
| C-03 | arb.u. in Figs. 3 and 4 allows different scales | yes | C12 ratio added: no single scale connects them; kept | — |
| C-05 | the sentence is about the maxima, where C12 is larger on the positive side | partly | verdict lowered from Contradicted to Unsupported; severity kept, since the multigrain reading of a whole polarity does not follow | Results p. 8, Fig. 4: at the single highest point the statement holds numerically |
| C-06 | a projection returns C6 and C12 separately | yes | none | — |
| D-02 | the equations are given and Fig. S3 shows the trend; p. 11 states a floor | yes | none | — |
| D-03 | both metrics are calibrated and printed; nothing turns on which correlates best | no | severity lowered to Minor | p. 9 gives both equations and S4 both calibrations; no headline claim depends on the ranking, so adding coefficients leaves conclusions standing |
| D-04 | only the geometry of the pattern matters | yes (noise bias, signal level) | none | — |
| D-05 | the maps themselves allow comparison | yes, D-07 | none | — |
| D-06 | agreement is after alignment and clearest in averages (p. 10-11) | yes | offset-removed RMS added: still above the Kerr spread; kept | — |
| D-07 | profiles agree; instruments use separate preparations | yes | none | — |
| D-08 | S4: F6 has the better absolute agreement; means match | yes | none | — |
| D-09 | the paper states the floor itself (p. 11) | no | answered: pp. 11-12 go on to claim resolution across the probed range, so the limit is not carried through; kept | — |
| E-02 | it is called an estimate, with calibration frames stored once | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Orientation averaging said to remove harmonics and send F6 to baseline | random 1/√N residual; ratio and noise conditions stated | group_C, 06, group_B, ref_14 | C-01, C-02, B-09 | C-02 Contradicted to Partially Supported; High to Medium |
| 2 | C-05 judged against lobe means only; "highest points" reply understated | both readings given | group_C, 06 | C-05 | Contradicted to Unsupported |
| 3 | D-03 rated Major for a missing statistic | Minor; moved from I-3 to Section 4 | group_D, 06 | D-03 | severity Major to Minor |
| 4 | Lensless estimate used 7.8 µm with a 200 px radius | 12 µm, 12-18 mm | group_A, 06 | A-04 | no |
| 5 | r outside hatched region depended on a rough mask | range given; mask noted | group_D, 05 | D-07 | no |
| 6 | Kerr range, stripe values, "overlap heavily" | numbers revised | group_D, group_B, 06 | B-09, D-07, D-09 | no |
| 7 | 30° addition in C12 attributed to C-002 | given as arithmetic | group_C | C-05 | no |
| 8 | Correction notice cited without a table entry | C-014 added | citations.json, 06 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. [35]), only the statement that it could not be judged; C-014, only the notice that ref. [11] has a publisher correction. No verdict or severity rests on either.
