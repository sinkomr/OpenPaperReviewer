# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and review files, not the reasoning behind them)
Web access: yes

## 1. Sources

Result error or could not open: none for the sources as records. One use error was found: two statements attached a claim about the anneal recipe to C-012, whose abstract does not give it (corrections 1 and 2).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Pacuski et al. 2020 | abstract | error (in two statements) | unsupported | statements reworded; source kept for what its abstract says |

Valid: C-001 to C-011, C-013, C-014 (13 sources); C-012 valid as now cited.

How checked: record lookup on the 13 original entries (12 matched; C-002 differed only in year, preprint 2012 against published 2013, confirmed on Crossref as Nat. Commun. 4, 1474, 2013). Quotations of C-001, C-002, C-004, C-006 and C-013 were matched against the downloaded preprint or manuscript text. Abstracts of C-003, C-005, C-007 to C-012 and C-014 were reread from OpenAlex. C-014 was added in this phase (a correction notice named in Phase 1). Publisher full texts were not tried again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-1 | 0.67; 1.5 | 0.67; 1.52 | 4168/6187; 15.7/10.3 | yes |
| C-05, F-05 | ≈12, ≈9, ≈3.9 | 12.5, 9.0, 3.9 | 4168/334, /462, /1069 | yes |
| D-06 | 4.2; 3.7 | 4.24; 3.7 | 12605/2970; 23000/6200 | yes |
| D-01 | 6.4–8.1; 2.1–2.7; 3.0 | same | 12605/1973…/1547; 4168/1973…/1547; 12605/4168 | yes |
| E-01, I-4 | ≈15.6 min ramp; 18× dwell | 15.6; 18 | (800−20)/50; 90/5 | yes |
| E-02, I-4 | 3 µm; 5.5× | 3.0; 5.45 (4.9 with 1.8 µm/h) | 2×1.5; 3/0.55 | yes, range added |
| A-02 | 11.6 min | 11.6 | (800−220)/50 | yes |
| Topic 1 | 300–500 counts | 320–500 | 1870−1550, 2900−2450, 3600−3100, 3120−2700 | yes |
| B-05, I-3 | chord 81 vs 63–72 nm; bare ≈30 % | 56–99 vs 20–70 nm; bare 17–31 % | thresholds 0.9–1.3 nm on the embedded Fig. 2 image | no: not reproduced; replaced |
| B-01 | bare 30–32 %, 39 % (LV) | 22, 28, 34 %, 53 % (LV) at 1.1 nm | as above | partly; replaced, verdict unchanged |

Figure values behind Major findings (Fig. 3b–d, Fig. 4a3) were reread from the rendered pages and agree.

## 3. Quotations

All 35 claim texts were matched mechanically: 33 exact. A-02 and C-04 were not matched because of a line-break hyphen and a page break; both were checked by hand and are verbatim. The short quotations in the synthesis and scrutiny blocks for Major findings were checked by eye and are verbatim.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks, synthesis table and claims.json before this phase. claims.json was rebuilt from the registry and blocks after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Open and crucible controls (Sec. 2.2.5) and the PL ordering show confinement helps | yes, I-2 and the block | none; the PL ordering does not show vapour pressure or vacancy filling, and Sec. 6 restates them | — |
| B-05 | Fig. 2a visibly shows merging; Sec. 6 says only "appears to be particularly helpful" | partly | none; the abstract states "continuous monolayers" as a conclusion, from one image with bare hBN | — |
| C-06 | Sec. 4.1 and 5 already state lower intensity and broader lines; "comparable" means same order, and one CSA piece exceeds the WAF mean | yes, I-1 | none; Sec. 6 and Sec. 1 still say comparable, with one piece per condition and a second series of unstated settings | — |
| C-07 | Sec. 5 argues from the longer trion lifetime [47]; the Conclusions do not repeat the trion argument | yes, I-5 | none; it is the Discussion's argument for crystalline quality, and doping is not controlled | — |
| E-01 | Sec. 2.2.2 openly gives 5 min as the hold time and the 50 °C/min ramp | yes, I-4 | none; Abstract and Sec. 6 call it the required processing time | — |
| E-02 | Removing a 1.5 h Se flux obviously saves Se | yes, I-4 (ratio about 5) | none; the narrower Se statement stands, nitrogen is not shown, and a headline claim that stands only in part is Major | — |
| F-05 | A ninefold PL gain over open annealing without flux, with PL taken as a vacancy indicator [39] | yes, I-2 | none; PL has other causes and no vacancy measure exists | — |
| F-06 | "Opens route" is prospective and Sec. 6 says "potential" | partly | none; "definitively eliminate" rests only on F-05 | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | WAF recipe attributed to C-012, abstract has no recipe | stated as the paper's own statement, not checked | group_C, ref_26, citations.json | C-06 | no |
| 2 | "[26] and the group's work use flux annealing" not checkable from the sources listed | rests on C-001; [26] and [34] marked as not established | group_F, ref_26, citations.json | F-09 | no |
| 3 | AFM estimates not reproduced | recomputed values and thresholds | group_B, 06_synthesis | B-01, B-05 | no |
| 4 | F-03 High confidence although [45] was read only as abstract | confidence Medium | group_F, 06_synthesis, claims.json | F-03 | no (confidence only) |
| 5 | C-01 gave 1.66/1.63 eV as the paper's peaks | 1.65/1.62 eV (paper), 1.659/1.627 eV (source) | group_C | C-01 | no |
| 6 | Cross-series comparison assumed equal measurement settings | caveat added | group_D, 06_synthesis | D-07 | no |
| 7 | C-002 identifier was the preprint for a published reference; C-013 quotation did not show the assignment context well; used_for incomplete | DOI, fuller quotation, used_for updated | citations.json | — | no |
| 8 | Correction notice for [15] had no citation entry | C-014 added | citations.json, 06_synthesis | — | no |
| 9 | Citation verification recorded as partial although every entry is confirmed | set to all, with the access caveat stated | 06_synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement it does not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read only as abstracts (Appendix C of the synthesis). References of the paper that no finding relies on were checked as records only and are not citation entries.
