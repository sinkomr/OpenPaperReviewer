# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Robinson et al. 2014, thresholds | metadata | could not open | none | stays unverified; C-02 holds for any threshold above 10.9 eV; C-03 estimate states the assumption |
| C-013 | Ishikawa et al. 2020 | metadata | could not open | none | stays unverified; no finding rests on it |
| C-014 | Matsui and Akaogi 1991 | metadata | could not open | none | stays unverified; potential judged from the paper's Fig. 10 and C-002, C-009 |
| C-015 | Egerton et al. 2004 | metadata | not opened | none | stays unverified benchmark; the arithmetic is shown in C-03 |
| C-016 | Wilkinson et al. 2016 | metadata | not opened | none | stays unverified benchmark; record lists an addendum |
| C-017 | Corrigendum to the paper's ref. [41] | metadata | not opened | none | only its existence is reported |

Valid: C-001 to C-011 (11 sources). `verify_citations.py`: first run 14 match, 3 mismatch (C-001 preprint year, C-011 online/issue year, C-017 entry without authors); after correcting the reference texts, 17 of 17 match. Titles or authors in the first draft of `citations.json` (C-003, C-012) were set to the Crossref or OpenAlex records.

C-002, C-003, C-004 were reopened on PubMed Central; C-005, C-007, C-008, C-011 on OpenAlex (abstracts); C-006 on OSTI; C-009 and C-010 on arXiv (abstracts); C-001 from the local copy of arXiv:1806.09756v2. The quotation logged for C-005 was not verbatim and was replaced.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 displacements, Fig. 4 at 2 s | 0.0016 | 0.0016 | 8400 e/Å² × 10²⁰ × 1.93×10⁻²⁷ m² | yes |
| Fig. 1 | 0.017 | 0.0167 | 400 × 216 = 8.64×10⁴ e/Å² | yes |
| Fig. 3 | 0.09 | 0.090 | 1300 × 360 = 4.68×10⁵ e/Å² | yes |
| Fig. 4 at 500 s | 0.41 | 0.406 | 4200 × 500 = 2.1×10⁶ e/Å² | yes |
| McKinley–Feshbach, O | 1.9×10⁻²⁷ m² | 1.92×10⁻²⁷ m² | Z = 8, 200 keV, Ed = 18 eV | yes |
| Eq. 1 | 0.305 K; disk about 0.16 K | 0.305; 0.160 K | I/e × 0.91 eV/nm = 0.853 W/m; κ = 8.4 W/m/K; ln(12500) = 9.43 | yes |
| Maximum transfers | 10.9, 32.7 eV | 10.96, 32.8 eV | 2E(E + 2mc²)/(Mc²) | yes |
| ΔG gap, Fig. 10c at 2600 K | 0.07 eV/atom | 0.069 | 0.037 − (−0.032) | yes |
| Calorimetric gap | 0.009 eV/atom | 0.0090 | 2.61 kJ/mol ÷ 96.485 ÷ 3 atoms | yes |
| Rate ratio at 2200 K, rescaled | about 8 → about 2 | 9.1 → 2.4 | Eq. 4, ΔEa 1.40/1.55 eV, Δμ 0.095/0.019, then 0.086 | corrected |
| Fig. 8 lengths | rutile 30–110, anatase 150–400 nm | rutile about 30–150, anatase about 80–250 nm | 100 nm bar = 92–95 px; image height is only about 450 nm | **no; corrected** |
| Fig. 9c widths | 7.5 → 5 nm | about 6.5–7.5 → 5 nm | 10 nm bar = 95 px | yes (±0.5–1 nm) |
| Mass fraction | 14 %, 27 % | 13.6 %, 27 % | two 10 nm spheres over a 9.9 nm cylinder | yes |
| D-02 | about 6 standard errors | 6.1 | 0.6 ÷ (0.07·√2) | yes |

Light contrast: the thin line in Fig. 4a (about 90 nm) and the bright arc in Fig. 7a are both visible in the embedded images.

## 3. Quotations

All 33 claim texts were matched by `build_claims.py`: 29 exact; A-05, A-07, D-02 as words only and B-04 not found, each then checked by hand (page breaks and hyphenation) and verbatim.

## 4. Consistency

No claim differed between its block and the synthesis table before the changes below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Major) | The light contrast in Figs. 4a and 7a was itself recorded under dose, and very short exposure already changes tracks | no | answered: those images are no proof of intrinsic contrast, but none is shown dose-free and a mass deficit remains possible; kept | — |
| A-08 (Major) | Outlines do not change under exposure, interiors are still amorphous, images were taken at once | no | severity lowered to Minor | §2.1 p. 5 and Fig. 1 (no change of outline over 216 s); §2.2 p. 13 and Fig. 7 (no lattice inside tracks); §4 (immediate acquisition). The size and shape comparisons stand; a record of dose is missing |
| C-03 (Major) | Change is already seen within seconds, at about 0.001 displacements per atom, and slows after 100 s | partly | verdict Unsupported → Partially Supported, severity Minor | §2.1 p. 8 and Fig. 4c–g (onset at 2 s, slows after about 100 s); Fig. 2g–i. Knock-on is unlikely to dominate; only the stated reason and "extremely low" need correction |
| D-04 (Major) | Fig. 8b shows uniform tracks over the lengths at which rutile changes shape | no; the review said the lengths barely overlap, which was a misreading | verdict Partially Supported → Supported | §2.2 p. 14 and Fig. 8b: tracks of about 80–250 nm, uniform; rutile changes shape above about 60 nm [C-001]. Missing profiles and one ion energy are stated as caveats |
| E-05 (Major) | The statement reports the model, the same potential for both polymorphs | yes, in the block: the potential's stability gap is about eight times the measured one | none | — |
| E-08 (Major) | Fig. 9 shows the different regrowth directly | yes | none | — |
| F-01 (Major) | Density is part of crystal structure, and the simulation uses the same ion in both | no | answered: text now says so; kept, since the experiment mixes ion energies and the potential is not validated; "blocked by D-04" removed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 8 lengths misread; synthesis said rutile shape changes occur only at short lengths | Lengths re-read; D-04 re-judged; synthesis I-2 (old) removed and F-01 rewritten | group_D, group_F, 05_methods, 06_synthesis | D-04, F-01 | yes: D-04 Supported, none |
| 2 | Knock-on finding ignored the timing in the paper | C-03 re-judged | group_C, 06_synthesis | C-03 | yes: Partially Supported, Minor |
| 3 | C-04 leaned on C-03 as Unsupported | Re-judged; "blocked by" removed | group_C | C-04 | yes: Partially Supported, Minor |
| 4 | A-08 severity | Defence recorded | group_A, 06_synthesis | A-08 | severity Major → Minor |
| 5 | A-04 did not face the dose history of Figs. 4a, 7a | Added | group_A, 06_synthesis | A-04 | no |
| 6 | Rescaled rate ratio 8 → 2 | 9 → 2.4 | group_E, 06_synthesis | E-05 | no |
| 7 | Two synthesis statements (d(101) spacing; dashed-curve prefactor) traced to no claim or methods topic | Added to methods Topic 2 and the E-06 block | 05_methods, group_E | E-06 | no |
| 8 | C-005 quotation not verbatim | Replaced | ref_22 | F-01, E-08 | no |
| 9 | Source table placeholder; [10] missing from abstract-only list | Filled; added | 06_synthesis | — | no |
| 10 | Run record said citation verification none | partial | run.json | — | no |

Final sweep: no source was found in error of attribution, so none had to be removed; a search of the phase files found no remaining use of the replaced quotation or of the old Fig. 8 lengths as a finding.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (the 73 and 18 eV thresholds used in C-02 and C-03), C-013 (none), C-014 (none; the MD is judged on the paper's figures and other sources), C-015 (the choice of displacements per atom as the quantity to compare, C-03), C-016 (data-deposit practice, methods Topic 6), C-017 (the existence of a correction to ref. [41]).
