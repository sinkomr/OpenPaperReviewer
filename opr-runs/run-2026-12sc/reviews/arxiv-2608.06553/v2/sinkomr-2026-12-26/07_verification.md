# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Each source exists, its record matches, and it was opened as the arXiv copy. One had a statement attached to it that it does not make; it was corrected.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Phan et al. 2022 | full_text | error | unsupported (statement about vortex depinning) | statement corrected; status corrected; no verdict rested on it |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources). Record lookup: 8 matches. All 8 recorded quotations were matched mechanically against the downloaded arXiv texts. C-001 (field-angle data, controls, vortex discussion, g range), C-002 (disorder results, Fig. 2), C-003 (Table I) and C-007 (text search for directional relaxation) were read again for the statements attached to them.

Reference-list findings about the paper were checked by identifier lookup: the linked DOI for [14] is not registered and 10.1038/s41467-020-20690-3 is the Papaj–Fu article; the DOI linked for [22] has first author Fornieri; the DOI linked for [57] is another article and 10.1007/BF00618215 is Turneaure et al.; the record for [47] has Nadeem, Fuhrer, Wang.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-3 | ħ/τ ≈ 1.8 meV, about 23 Δ0 | 1.83 meV, 22.9 | τ = 1.57 m²/Vs × 0.0403 mₑ / e = 0.36 ps; ħ/τ ÷ 0.08 meV | yes |
| D-03, D-08, I-2 | Fig. 4(a), 0.15 T: ∥ −0.35, ⊥ −2.45, 45° data −2.35, model −1.45 % | −0.35, −2.5, −2.35 to −2.45, −1.45 | Figure crop at 600 dpi; (−2.5 − 0.35)/2 = −1.43 | yes, within reading error |
| D-08 | about 40 % short | 38 % | (2.35 − 1.45)/2.35 | yes |
| D-08, I-2 | Fig. 4(b): data −2.4, model −2.0 % | −2.32 to −2.40, −1.98 | Figure crop | yes |
| B-06, I-4 | −0.55, −1.7, −3 % at 0.08 T | −0.56, −1.75, −2.65 % | Fig. S6(g) at 700 dpi; agrees with Fig. 4(b) ⊥ at 0.08 T | no for the third value; corrected |
| B-06 | three to five times | 3.1 to 4.8 | 1.75/0.56; 2.65/0.56 | yes |
| D-04 | Bc = 0.079, 0.070 T | 0.079, 0.070 | 2 × 0.08 / (g × 0.05788) | yes |
| D-05 | Bc1 = 0.068, Bc2 = 0.093 T | 0.068, 0.093 | 0.08 / (1.02 ± 0.158) | yes |
| A-01 | 0° resonator 5.71 GHz | 5.71 | 1/(2π√(1.190 nH × 0.652 pF)) | yes |
| B-01, E-02 | turn-back 5–8 % in two devices | about 7 % (0°), under 5 % (45°) | Fig. 2(a,c): 0.7–0.8 of 10.5 ‰; about 0.4 of 11 ‰ | no for 45°; corrected |

## 3. Quotations

All 38 claim texts were compared with the paper mechanically. `build_claims.py` matched 29 exactly, 1 as words only (D-03, checked by eye against p.7) and missed 8 (A-04, A-05, A-09, B-01, B-07, C-06, C-07, E-04). A second match that ignores punctuation and line-end hyphens found all but C-06 and E-04, which are split by figures on the page and were checked by eye. None is a Major claim that failed to match. One other quoted phrase not found, in group A, is the review's own wording and not a quotation.

## 4. Consistency

No claim differed in tier, verdict, severity or confidence between its block, the synthesis table and `claims.json` (rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | SI V acknowledges small deviations, and the field-current angle dominates over the crystal | partly | answered with evidence: the between-device gap at 90° exceeds the 0°-to-90° change in one device | — |
| C-05 | p.7 and SI VIII say the model is clean-limit and that disorder is present | partly | none: the conclusions still use the clean fits to rank mechanisms and extract g and ηD | — |
| D-01 | The Summary says "qualitatively capture" | yes, in the narrower reading | none | — |
| D-02 | Zeeman alone needs an implausible g, so orbital terms are required | yes, in D-02 (does not favour the combination over orbital only) | none | — |
| D-03 | "Approximately", and it holds at low field | yes | none | — |
| D-07 | γ is stated to be phenomenological and Ref. [29] treats disorder | yes, strengthened | answered with evidence from Ref. [29], Fig. 2 | — |
| D-08 | "Excellent agreement" refers to the ∥ and ⊥ curves | yes: the text does not restrict it, and those curves are scaled separately | none | — |
| E-02 | Hook-like drop plus loss is what the model predicts | yes | none | — |
| E-03 | Earlier work used a distributed resonator where vortices are hard to rule out | partly | answered with evidence: Ref. [28] argued against depinning with controls | — |

No verdict or severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S6(g) value for the 45° device read as −3 % | −2.65 %; −1.7 refined to −1.75 | group_B, 00_extraction, synthesis | B-06 | no |
| 2 | Turn-back in the 45° device overstated | Stated as marginal | group_B, group_E, synthesis | B-01, E-02 | no |
| 3 | Ref. [28] said to "mention a vortex depinning transition below B*" and the ref file listed this as its limitation; it considered depinning and argued against it | Restated | group_E, ref_28 | E-03, E-04 | no |
| 4 | Present work credited with adding orientation resolution over Ref. [28], which already had field-angle sweeps, rotated samples and controls | Restated | group_E, synthesis | E-03 | no |
| 5 | A statement of Ref. [29] was attributed to Ref. [28] | Attribution fixed | group_D | D-01 | no |
| 6 | Ref. [29] Fig. 2 evidence on anisotropy under disorder was not used | Added | group_D, ref_29, synthesis | D-07 | no |
| 7 | Ref. [50] cited for higher mobility without having been opened | Statement dropped | group_C | C-05 | no |
| 8 | Ref. [3] described without having been opened | Attributed to the paper | group_E | E-03 | no |
| 9 | Limits mentioned a web search that no file records | Removed | synthesis | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statements corrected above; C-001 remains in use only for what it says.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv versions; published versions were not opened.
