# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). The record lookup returned 5 matches.

- C-001 was also opened in its published version (PMC13085913) in this phase. The gate shift, trion insensitivity, 0.106 eV against 0.140 eV comparison and diffusion lengths used by the review are there.
- C-002 to C-005 were checked in the preprint text: recorded quotation and the statement attached to it.
- References 19, 26, 40 and 43 of the paper are mentioned in the phase files, but no verdict or finding rests on them as sources; they have no entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-2 | XT 8.6 (s.d. 2.5) and 16.5 (4.3), ratio 1.9, Welch t 4.8 | 8.57 (2.46), 16.48 (4.29), 1.92, 4.80 | nine points each, −10 to −2 V and 0 to +8 V, values of 00_extraction checked against Fig. 3b | yes |
| C-06, I-2 | E11 factor 3.0, r = 0.74 | 3.05, 0.742 | 32.0/10.5; 21 points | yes |
| C-05 | about a third of the mean, a quarter of the peak | 0.33, 0.26 | 10.5/32.0; 10.5/40.5 | yes |
| I-3, A-03 | 0.133 and 0.141 eV | 0.133, 0.141 | 1.082−0.949; 1.016−0.875 | yes |
| I-3 | 0.18 eV for (12,1) | 0.176 to 0.180 eV | 105/d + 70/d², d = 0.995 to 0.981 nm | yes |
| I-5 | α about 2.3, 5, 10 | 2.3, 5.6, 10 | 1/0.44; 1/0.18; 1/0.10 (figure values checked) | yes |
| B-02 | 0.53 ± 0.05, 0.30 ± 0.02 | 0.533 ± 0.047, 0.300 ± 0.020 | mean and standard error of four points | yes |

## 3. Quotations

All 27 claim texts were matched against the paper's text: 23 exactly, and 4 (A-01, A-02, C-03, D-02) as words only because of subscripts; those four were read against the text and agree. Quoted paper phrases in the Major blocks were compared by search and reading. One, in D-04, was a shortened phrase shown as a quotation ("neither is observed") and was fixed.

## 4. Consistency

Before this phase, no difference found between blocks, synthesis table and `claims.json`. After the corrections, `claims.json` was rebuilt from the registry and blocks with `build_claims.py`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 / I-3 | XT is much stronger relative to E11 than the pristine K sideband (Fig. 1f, Fig. 3b) | no | answered with evidence: counts against a pure sideband, does not identify a trion; kept | — |
| B-04 / I-4 | WSe2 hole density is relatively unaffected (p.5), so trion formation is unchanged; trion transfer is fast in ref. 11 | partly | answered: not shown by data; 1.3 ps is comparable with exciton transfer, not faster; kept | — |
| C-02 / I-1 | E11 falls from +3 to +9 V where WSe2 transport is flat (Fig. 3b,d), so the tube itself is being doped | no | answered; confidence High to Medium; verdict and severity kept | — |
| C-03 | Ref. 11 attributes the same shift to WSe2 doping | yes | none | — |
| C-06 / I-2 | XT varies less than E11 and the points are noisy | yes (factor 1.9 against 3.0, t = 4.8) | none | — |
| C-07 / I-2 | XT persists at the neutrality point; ref. 11 shows donor trion transfer | in the block, not in the synthesis | answered in I-2: neutrality not located; kept | — |
| D-01, D-08 / I-5 | α comes from Gaussian fits, and the drawn fit (about 10) is near 12.5; Fig. 4a may be another device | partly | answered in I-5 and D-01; kept | — |
| D-05 / I-5 | Resonance is the boundary of type-I, so type-II to resonant counts (p.5) | yes: different single devices is the main objection | none | — |
| D-06 / I-6 | Fermi-level equilibration puts the valence band nearer E_F | yes: relative to WSe2, a positive CNT moves down | none | — |
| E-02 / I-7 | The donor imaging and electrode comparison are new | yes | none; basis now the published ref. 11 | — |

No verdict or severity was lowered or raised. Each Major rating was re-checked against the rubric: each calls for a headline claim or substantial conclusion to be narrowed or given evidence.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 11 published version recorded as read only in part; review relied on the preprint | Opened the published text; citation entry, access notes, limits and wording updated | citations.json, ref_11.md, 06_synthesis.md, group_C.md, group_E.md | C-03, E-02 | no |
| 2 | C-03 said the preprint and published version attribute the shift differently | Published version gives both the metal contact and WSe2 defect doping | group_C.md | C-03 | no |
| 3 | I-5 and the figure caption alt text called Figs. 1e and 4a the same device; the paper does not say so | Wording changed; drawn-fit reply added | 06_synthesis.md, group_D.md | D-01 | no |
| 4 | Intensity-ratio reply to the sideband alternative was missing | Added | group_A.md, 06_synthesis.md | A-03 | no |
| 5 | E11 fall above +3 V not addressed | Added; confidence lowered | group_C.md, 06_synthesis.md, claims.json | C-02 | confidence High to Medium |
| 6 | I-2 omitted the paper's persistence-at-neutrality argument and overstated that the trion-origin argument lost support | Reworded | 06_synthesis.md | C-07 | no |
| 7 | I-4 omitted the paper's statement on WSe2 hole density; B-04 omitted ref. 11's transfer time | Added | 06_synthesis.md, group_B.md | B-04 | no |
| 8 | D-04 quoted a shortened phrase as verbatim | Ellipsis added | group_D.md | D-04 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining statement that the published ref. 11 was only partly read, apart from this log.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
