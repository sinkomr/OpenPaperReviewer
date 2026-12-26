# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Rix thesis | none | could not open | — | stays unverified |
| C-013 | Schaden thesis | metadata | could not open | — | stays unverified; unconfirmed DOI removed from identifier |
| C-014 | Letz and Parthier | full_text | error | misattributed | author form and title fixed; statement holds |
| C-019 | Yao-Leclerc et al. | abstract | error | misattributed | author name fixed; wording narrowed to synchrotron optics |
| C-020 | Corning data sheet | none | could not open | — | stays unverified |
| C-021 | Guesmi et al. | metadata | could not open | — | stays unverified |
| C-022 | Görling et al. | metadata | could not open | — | stays unverified |
| C-023 | JCGM 100:2008 | none | could not open | — | stays unverified |

Valid: C-001 to C-009, C-015, C-016 (11 sources). Their recorded quotations were matched against the downloaded copies; those broken by column layout were checked by eye. `verify_citations.py`: 12 matches, 4 mismatches (C-009, C-014, C-015 year of the preprint; C-019 first author), 2 without identifier, 1 DOI not found (C-013).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 probe filling aperture | 4 % | 4 % | (100/500)^2 | yes |
| D-01 slit image | about 16 % | 15.7 % | pi×50^2 / (100×500) | yes |
| D-01 probe needed for 25 % | about 200 µm | 200 µm | 100/sqrt(0.25) | yes; with ±0.05 on each curve the loss is 25 ± about 9 % |
| D-01 loss at 150 nm | 25 % | 25 % | (0.75−0.56)/0.75 | yes |
| D-02 ratios | 35 %; 10^4; 10^6 | 35 %; 1.1×10^4; 1.1×10^6 | (0.43−0.28)/0.43; 10.7 kJ/1 J; 1.4×10^8 / 127 J/cm2 | yes |
| E-03 180 K | 3×10^5 /s; 3×10^-11 cm2/s; 40 µm | 2.8×10^5; 3.4×10^-11; 38 µm | 10^13 exp(−17.41); a^2 r/6; sqrt(6Dt), t = 72 000 s | yes |
| E-04 183 K; 300 K | order 10^5 /s; about 1 mm | 3.7×10^5; 1.2 mm | same, with 183 K and 300 K | yes; reading of the 300 K value corrected (no. 4) |
| F-01 | 2.3 days; 2.8 h | same | 1 J / 5 µW; 1 J / 100 µW | yes |
| F-02 | 0.55 µW; 30 years | 0.55 µW; 32 years | 1 J / 21 d; 1 J / 1 nW | yes |
| A-03 | 0.04 %; 3.8 J; 35 J | same | 0.001×0.4; ×9500 J; ×87 000 J | yes |

Figs. 2–4 were rendered again at 300 dpi. The readings behind B-01, D-01, D-03 and C-04/C-06 agree within about 0.01.

## 3. Quotations

All 27 claim texts were matched against the plain-text extraction: 25 exact. D-04 and E-04 were checked by hand and are verbatim (split by a figure and by end-of-line hyphenation). C-07 quotes the Sec. I wording; Sec. V says "samples" where Sec. I says "crystals".

## 4. Consistency

No difference between blocks, synthesis table and the draft `claims.json` was found by `build_claims.py` before the changes. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01, C-05 | DC1 lost most with least absorbed energy; cooled crystals recovered | partly | answered with evidence (excludes condensation, not an illumination-made film) | — |
| B-01 | every departure is within the drawn error bars; the claim says "measurable" | no | verdict raised to Supported; severity Major → none; confidence High → Medium | Fig. 2 and caption; Sec. II (±0.05): no point clearly differs from the reference, so the claim holds at that resolution, which the review states |
| C-06 | "investigated temperatures"; more dose when cold; offsets disclosed as drift or residue | yes | none; the conclusions ignore the untested offset and the warm-up | — |
| C-07 | the abstract limits itself to investigated temperatures | partly | none: Secs. I and V still say 183 K or below for both | — |
| D-01 | UC1 and UC2 each change between their own spectra; spatial average underestimates local loss | no | answered: the reference-crystal alternative was dropped; bulk damage in the spot still not shown | — |
| D-02 | Table I states the laser energies | no | answered: energy omission alone is Minor; Major rests on D-01; confidence High → Medium | — |
| D-03 | 110 K curve is within uncertainty, at eight times the 1.2 kJ energy | no | verdict raised to Supported; severity Major → none | Sec. III p. 4, Fig. 4, Table I: the claim is worded "within experimental uncertainty" and the curve is within it |
| E-04 | offered as a qualitative picture; out-diffusion matters for a 100 µm spot | partly | answered with evidence; wording of the estimate corrected; severity unchanged | — |
| F-05 | lamp results on the doped crystal and laser results on undoped ones agree | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 called departures of about one standard uncertainty "at or beyond" the error bars | combined uncertainty stated; re-judged | group_B, 06 | B-01 | yes: Partially Supported/Major → Supported |
| 2 | D-03 judged narrower than a claim already worded within uncertainty; "about as far below" overstated | re-judged, comparison fixed | group_D, 06 | D-03 | yes: Partially Supported/Major → Supported |
| 3 | D-01 listed a reference-crystal difference as able to give the curves, though each crystal changes between its own spectra | removed; within-crystal change stated | group_D, 06 | D-01, D-02 | no (D-02 confidence lowered) |
| 4 | 300 K diffusion length used against the mechanism for both spot sizes | limited to the lamp spot | group_E, 06 | E-04 | no |
| 5 | C-019 first author and C-014 author form wrong; C-019 wording broader than the abstract | fixed; noted that C-019 is the paper's [32] | citations, 01, group_A, group_C, 06 | A-01, C-05 | no |
| 6 | C-013 DOI not confirmable | removed from identifier | citations | E-03 | no |

Final sweep: no source is marked removed; the two corrected sources are used only in their corrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012, C-013 (the barriers and transport calculation; E-03 is Cannot Evaluate); C-020 (the 248 nm comparison in A-03); C-021 (single-photon absorption through defects, D-01 literature note); C-022 (reference triage only); C-023 (the repeatability and dose-uncertainty benchmark in 05_methods, Topics 1 and 2). No Contradicted verdict or Critical severity rests on any of them.
