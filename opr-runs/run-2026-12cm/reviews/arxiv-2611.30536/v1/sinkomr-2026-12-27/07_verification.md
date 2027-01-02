# Verification log

Done in a fresh context: yes
Web access: yes (limited by a proxy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Yaseen et al. 2019 (ref. [39]) | abstract | could not open (full text) | — | stays unverified; the review claims only that the abstract gives no curve shape; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources). `verify_citations.py`: 9 of 9 records match.

How re-opened in this phase: C-001, C-003, C-008 from the saved preprint texts; C-002, C-005, C-007, C-009 abstracts through Europe PMC; C-004 full text through Europe PMC XML (access raised from abstract to full_text); C-006 from the PMC article page. The PMC full text of C-005 could not be re-opened (challenge page), so it stands on its abstract. The correction to C-006 was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | 1.2 molecules in 2 mL at 1 zM | 1.20 | 1e-21 x 2e-3 x 6.022e23 | yes |
| D-01, I-1 | 4e-7 per 20 µm^2 spot | 3.8e-7 | 1.2 x 2e-5 / 64 mm^2 (all molecules on the chip) | yes |
| D-02, I-1 | 0.002 molecules per mm^2 | 0.0018 (R6G and p-ATP) | 1e-21 x 3e-4 x 6.022e23 / 100; 4.32e-4 L / 144 | yes |
| D-02 | 6,000 and 8,000 times over | 5,500 and 8,300 | 10/0.0018; 15/0.0018 | yes, rounded |
| D-03 | fM-zM overstated about 550 times or more | 555 (fM, aM; zM per spot), 5,500 (zM per mm^2) | 1e6/1.8e3; 1e3/1.8; 2e-5/3.6e-8; 10/0.0018 | yes |
| D-04, D-05, I-1 | at most 4e-4 per spot at aM | 3.8e-4 | 1.2e3 x 2e-5 / 64 | yes |
| D-06, E-03, I-1 | peak areas change 7-25 times over up to 1e9 in dose | 7, 5, 16, 25 | Fig. 6 at 300 dpi: 176/25; 290/57; 525/32; 0.75/0.03 | yes (Fig. 6b spans 1e6) |
| C-05 | Fig. 3b ratios about 1.5-2 times the printed EFs | typically about 2 (1.2-2.9 by peak) | crop at 1200 dpi: (cavity height / p-Ag height) x 20 = 18-39 (Cavity 1), 38-73 (Cavity 2) | wording corrected |
| C-02 | margins at 514 nm 1.1-2x (printed EFs) | 1.2-1.5 from printed EFs | 30/20; 11/9 | block and synthesis wording corrected |
| B-02, B-05 (Fig. 1f) | 18 vs 2 (510 nm); 7-11 vs 2.5 (630 nm), x1e6 | as stated | read at 300 dpi | yes |

SI Table 1 was read from the page image. Fig. 4b and Fig. 5c, d (the basis of the Critical findings) were re-read at 300 dpi and agree with the review.

## 3. Quotations

All 34 claim texts were matched with `build_claims.py`: 29 exact, 2 as words only (A-01, D-08), 3 not found (A-02, C-04, C-05). Checked by hand: A-01, D-08 (page numbers and line breaks interrupt the text) and A-02 (hyphenated line break) are verbatim. C-04 and C-05 are joined figure labels, read from the Fig. 3 image and correct. No quotation was mislocated.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes. No mismatch remains between blocks, synthesis table and `claims.json`. Blocked-by entries corrected: D-10 listed D-09, which is Supported; D-07 and D-08 fail on their own grounds.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Only a few regions gave signal (p. 10), so the shown spots are those where molecules landed. | no | answered with evidence: the beaker holds about one molecule, too few for several regions; wording "at most spots" corrected | — |
| D-02 (Critical) | The counts are deliberate overestimates; fewer molecules only strengthen the sensitivity claim, and "few" is an upper bound. | partly | none: the table is thousands of times above its own inputs, and at the true density the detection the sentence quantifies cannot occur | — |
| D-03 (Critical) | The quoted sentence says occupancy is much less than one, which is true. | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Critical to Major) | SI p. 24 with the Methods volumes: occupancy below unity holds. The table errors and the "single molecule range" inference remain, and the headline consequences are carried by D-02 and D-08, both unchanged. |
| D-05 (Major) | aM spectra show R6G lines at every spot (Fig. S3a). | partly | answered with evidence: at most 4e-4 molecules per spot at aM | — |
| D-06 (Major) | The signatures are plainly visible (Figs. 5, S3). | yes, D-01 | none | — |
| D-08 (Critical) | Fig. 4b shows R6G lines with fluctuations at two spots. | yes, I-1 and I-2 | none | — |
| D-10 (Major) | DMAB comes from p-ATP, so its bands still signal p-ATP. | no | answered with evidence: presence of the parent does not tie it to the dose | — |
| C-02 (Major) | The matched cavity leads in all four analyte-laser panels, and the reflectance moves by about 130 nm. | partly | answered with evidence; severity kept: single spectra and margins of 1.2-1.7x leave the headline needing replicates | — |
| F-01 (Major) | Evaporation, spin coating and plasma etching are scalable processes, and 1 µM signals are strong. | yes, F-01 | none: scalability is untested for this stack and the ultralow sensitivity falls with D-01 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "bands at most spots" and "all six spots" ignored that zM signal was found only in a few regions | reworded as the spots shown, with the budget argument | group_D.md, 06 | D-01, D-11 | no |
| 2 | D-03 judged Contradicted although its first clause holds | Partially Supported, Major | group_D.md, 06, claims.json | D-03 | yes |
| 3 | zM per-mm^2 entry said to follow from the mislabelled row | it is a further ten times above the per-spot entry | group_D.md, 06 | D-03 | no |
| 4 | aM spectra of Fig. S3a not set against the molecule budget | added | group_D.md, 06 | D-05 | no |
| 5 | C-05 ratio stated as 1.5-2 times | typically about 2, with per-peak range | group_C.md, 06 | C-05 | no |
| 6 | C-02 and D-10 replies not addressed | added | group_C.md, group_D.md, 06 | C-02, D-10 | no |
| 7 | Wrong blocked-by entries | removed | group_D.md, claims.json | D-07, D-08, D-10 | no |
| 8 | Access levels and limits out of date | updated | citations.json, ref_10.md, 05, 06 | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. [39]); only the note that its abstract gives no curve shape (E-01, synthesis section 6). No verdict or severity depends on it.
