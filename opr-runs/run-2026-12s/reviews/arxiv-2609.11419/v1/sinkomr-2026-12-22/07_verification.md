# Verification log

Done in a fresh context: yes
Web access: yes (journals.iucr.org refused by the session's network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Welzel et al. 2005 | abstract | error | unsupported | patch: cited only for the established method and grain-interaction model; the averaging argument now rests on geometry (A-03 block, methods topic 1, synthesis) |
| C-013 | Schuler et al. 1997 | metadata | could not open | | stays unverified; used only for the reference record |

Valid: C-001 to C-011, C-014 (12 sources). Records: all 14 match (C-004 and C-014 on a second lookup after HTTP 429). C-001 full text re-read at the passages used; abstracts of C-002, C-003, C-004, C-005, C-014 re-read. For C-006 to C-011 the Phase 4 quotation and URL were checked against the statement attached to them.

Notices: C-005 has a publisher correction (already recorded). C-004 has an erratum (doi:10.1063/5.0022340) that Phases 1 and 4 had not recorded; its text was not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-05 | lateral transit, tens of ns | 37.5 ns | 0.3 mm / 8 km/s (speed assumed) | yes |
| A-03 | 30 to 90 degrees at Phi=60 | 30 to 90 | cos(beta) = cos(chi) sin(60), range 0 to 0.866 | yes |
| E-08 | 0.0215, 0.0201, 0.0163, 0.0120 | same | Fig. S4 values minus Fig. 4c dark values | yes |
| E-08 | 96% and 54% of bulk jump | 96%, 54% | 0.0215/0.0224; 0.0120/0.0224 | yes |
| E-08, E-10 | PM matches static 170 K within 0.0015 | 0.0003, 0.0006, 0.0014, 0.0008 | Fig. S4 minus Fig. 3b | yes |
| F-02 (Contradicted) | ratio 2.9, 3.0, 2.7 | 2.89, 3.03, 2.65 | 0.0234/0.0081; 0.0445/0.0147; 0.0455/0.0172 | yes |
| B-04 | 0.0202, 0.0187, 0.0140, 0.0103 | 0.0202, 0.0186, 0.0140, 0.0102 | 170 K minus 90 K | yes, to reading precision |
| C-01 | predicted about 1.7 times measured | 1.7 | 0.017 / [(2.5349-2.5272)/sin^2(60)] | yes |
| D-03 | about 6 and 2.3 | 5.75, 2.27 | 0.0161/0.0028; 20/8.8 | yes |
| D-04 | 0.64% strain | 0.64% | 0.0161/2.5333 | yes |

Figure values behind E-08, E-10 (Figs. 3b, 4c, S4) and F-02 (Fig. S6b) were looked at again on the crops.

## 3. Quotations

All 36 claim texts were matched against the paper's text: 23 exact, 10 on words only (symbols and line breaks), 3 not found by the match (A-02, D-01, E-05). Those three were compared by hand with the layout text and are verbatim and correctly located. The paper quotations added in this phase (pp. 2, 3-4, 8, 9, 10) were read in the text.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table before this phase. `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (was Major) | The paper says sectors "mainly probe" families and that IP planes are "closer to" parallel; its comparisons are between sectors | no | severity lowered to Minor | Methods pp. 3-4; Fig. 1c. The wording "isolate grain families" is too strong (verdict unchanged), but B-05, E-08 and E-09 stand for sector averages and F-05 does not need pure families, so no conclusion changes |
| D-05 | Films are granular, so grains relax sideways and substrate bonding is the constraint (Fig. 1a; ref. 28; C-001 on substrate-attached grains) | only in part ("grain boundaries may relax this") | answered with evidence; severity stays Major: grain connectivity is not characterised and no unconstrained control exists | — |
| E-10 | "Selector" means the metric reached (p. 2), with no different dynamics (p. 8) | no | answered; stays Major: pp. 2, 9 and 10 also claim a selected pathway and a role in ultrafast switching, and the data are at about 100 ps resolution | — |
| F-04 | Granular films; 80 K photoinduced metal sits at the static substrate-constrained spacing | in part | answered; stays Major: the 80 K match concerns V2O3/sapphire only, and the general statement covers three films with no unconstrained control | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-012 cited for a statement its abstract does not make | reworded; status corrected | group_A.md, 05_methods.md, citations.json, 06_synthesis.md | A-03 | no |
| 2 | A-03 rated Major although the review's own verdicts leave every conclusion standing | severity Minor; finding I-3 moved to the minor points | group_A.md, 06_synthesis.md, claims.json | A-03 | no (severity only) |
| 3 | Confinement argument stated without saying it assumes a laterally connected film; the granular-film reply was not addressed | condition stated, reply added and answered | group_D.md, group_E.md, group_F.md, 05_methods.md, 06_synthesis.md, citations.json | D-05, E-10, F-04 | no |
| 4 | Erratum to ref. 28 not recorded | recorded as found, unread | 01_checklist_and_references.md, ref_28.md, citations.json, 06_synthesis.md | D-05 | no |
| 5 | "et al. and co-authors" in the source table | wording fixed | 06_synthesis.md | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Schuler et al.), record only; no verdict rests on it. Also unchecked: the values the paper takes from refs. 20 and 22 (C-003, C-011), and the ref. 28 erratum.
