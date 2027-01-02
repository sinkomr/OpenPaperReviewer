# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | A. Wang et al., arXiv:1609.04003 (2016) | full_text | error | unsupported | Statement corrected. It is a transport study whose own powder neutron pattern is at 300 K; the smooth lattice parameters are cited from Guo et al. F-08 now rests on C-007; synthesis and Phase 1 entry reworded |
| C-017 | Tremel and Hoffmann (ref. 12) | metadata | could not open (record only) | — | Added to the table as unverified; F-04 rests on C-009 |
| (dangling tag) | "[C-017]" in `05_methods.md`, with no table entry | — | error | other | Tag removed; the id is now used for ref. 12 |

Valid: C-001 to C-012 and C-014 to C-016 (15 sources). Records were looked up with `verify_citations.py`. C-009 was reported not found because the script truncates the DOI at "<"; Crossref holds the record. The C-012 year mismatch is preprint (2007) against journal (2008). Quotations of sources with a local full text were matched mechanically; the abstract quotations of C-003, C-009, C-014, C-015 and C-016 were compared with OpenAlex abstracts. C-002 was read again for the SOC and soft-mode statement: the review reports it faithfully; the source gives it in the text and shows no phonon spectrum. C-004's 0.31% orthorhombicity and 390 K Sb1 position, and C-005's Fig. 2 transition temperatures, were read in the sources.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 | 10° offset 2.15; 3° 0.20; 2° 0.09 | 2.24; 0.20; 0.09 | Fig. 4b vector coordinates; 2.24·sin²3°/sin²10° = 0.20 | offset corrected |
| B-03, I-1 | scatter 0.45, 0.48; SE 0.22; step −0.04 | 0.43, 0.49; 0.21; +0.08 | residuals about the gray line, 8 and 11 points; SE = √(0.43²/8 + 0.49²/11) | corrected |
| B-03, B-04, B-07, I-1 | limit about 4-5° | about 5° (background fixed); about 7° (slope fitted with step) | 0.08 + 2×0.21 = 0.51 → asin √(0.51/74.2) = 4.8°; 0.26 + 2×0.38 = 1.02 → 6.7° | corrected |
| D-02 | 1.999/1.995; 3.87/3.85; 2.31/2.49; 3.24/3.25; 20.41/23.41 | same | Table VII, Figs. 18, 19 | yes |
| D-04 | 0.092, 0.040, 0.016, 0.015 Å | same within rounding | Table II offsets × a | yes |
| E-02 | 29 meV/f.u. as cost of distortion | not isolated | Table III compares cells with different lattice parameters; Fig. 22a gives about 7 meV at 0.015 Å | corrected |
| E-04 | 0.016-0.030 Å | 0.016; 0.030 | 0.0035×4.48; 3.184 − 3.154 | yes |
| C-05 | ratio about 4.5 | 4.3-4.6 | Fig. 8: 95/22; 46/10 | yes |
| D-09 | 0.8 Å, 3.7% | 0.81 Å, 3.7% | 21.968 − 21.158 | yes |
| F-06 | 1.6 | 1.5-1.6 | 75/50, 75/46 | widened |
| F-07 | about 7 and 5 times | 7; 5 | 0.31%/0.045%; 0.0177×4.31 = 0.076 Å over 0.016 Å | yes |
| B-05 | seven points below 70 K; 2° about 0.02 higher | six below 70 K, seven up to 75 K; 0.024 | Fig. 12 | count corrected |
| B-11 | 0.9° | 0.89° | arctan(0.062/3.97) | yes |
| D-08 | 2.3×10⁻⁴, 2.4×10⁻⁴ | same | 0.51/2224.51; (0.062/3.97)² | yes |

## 3. Quotations

All 48 claim texts were matched against the paper text by `build_claims.py`: 47 exact, 1 (D-02) as words only, none missing. D-02 was checked by hand against Sec. IV H; the difference is the typesetting of χ².

## 4. Consistency

Verdict, severity and confidence were rebuilt into `claims.json` from the blocks. The one change (D-07) was made in both the block and the synthesis table. The ten Major claims each appear once in the issue headings (I-1: B-03, B-04, B-07; I-2: D-02, D-04, D-07; I-3: D-05, F-01, E-02, E-05). No headline claim is Critical; each headline claim rated Major has a narrower form that stands.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The 5° curve sits above the points, so a few degrees would show | yes, I-1 | numbers corrected; verdict and severity kept | — |
| B-04 | The 2° limit is measured (App. A) | yes: that is the x = 0.05 crystal | none | — |
| B-07 | Only a canting of about 10° was proposed to explain the anomaly | partly: no calculation shows a smaller canting cannot | none | — |
| D-02 | The differences are ties, and App. E says both models fit the NSF data equally well | yes: "consistently lower" still fails, and Sec. VII builds on "consistently, though modestly, favored" | none | — |
| D-04 | Sec. IV H says minimum and maximum displacements are reliably determined | yes, D-06: no profile, and no fit with Bi1 at 0.25 | none | — |
| D-05 | Sec. VII says only "consistent with" | yes: the abstract says "direct diffraction evidence" | none | — |
| D-07 | Z5+ needs canting as a second order parameter; FeTe is first order | partly; Table V covers the lattice part only, so it does not contradict the claim | verdict lowered from Contradicted to Unsupported; severity kept (the Z5− identification loses one argument) | for the verdict: Table V does not treat the magnetic part |
| E-02 | Sec. VI states that the amplitudes are near the limit of theoretical accuracy and that the tetragonal structure is the minimum | yes: Sec. VII still says the result is supported by DFT | 29 meV argument replaced | — |
| E-05 | Secs. V B and App. I state that SOC is omitted | yes: Secs. VI and VII use the result without that caveat | none | — |
| F-01 | Rare Bi-net case, with a Na-doping trend and related antimonides | yes, I-3 | none | — |
| Contradicted: B-11, C-05, D-09, E-04, F-06, F-07 | Typos or loose wording | yes: rated Minor or Cosmetic | F-06 basis extended with C-005 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4b estimates and the 4-5° limit, without the dependence on the background | Values from vector coordinates; about 5°, or 7° with free slope | group_B, synthesis, 00_extraction | B-03, B-04, B-07 | no |
| 2 | D-07 called Contradicted on Table V | Unsupported; reasoning restated | group_D, synthesis | D-07 | yes: Contradicted → Unsupported (Major kept) |
| 3 | 29 meV presented as the distortion's energy cost | Fig. 22a used; confound stated | group_E | E-02 | no |
| 4 | 2016 study described as temperature-dependent powder diffraction | Reworded; Guo et al. used | group_F, synthesis, 01, citations | F-08 | no |
| 5 | F-06 said the factor was 1.6 and did not use ref. 23's own values | 1.5-1.6, with ref. 23 Fig. 2 | group_F, synthesis | F-06 | no |
| 6 | "canting is another (D-09)" | D-08 | group_C | C-06 | no |
| 7 | "seven points below about 70 K" | "up to 75 K" | group_B | B-05 | no |
| 8 | Dangling [C-017]; ref. 12 missing from the table | Tag removed; ref. 12 added | 05_methods, group_F, citations, synthesis | F-04 | no |
| 9 | "Nine references read" omitted refs. 21, 22, 47 | Reworded | synthesis | — | no |
| 10 | Lee et al. soft mode without saying how it is reported | "no phonon spectrum shown" added | synthesis, ref_44 | E-02, F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the misdescribed statement about C-013.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (Tremel and Hoffmann, ref. 12), record only; it is named in F-04, whose verdict rests on ref. 13 (abstract). No Critical or Major finding and no Contradicted verdict rests on an unverified source. Several sources were read as preprints, accepted manuscripts or abstracts, as noted in `citations.json`.
