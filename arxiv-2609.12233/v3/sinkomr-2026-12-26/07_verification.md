# Verification log

Done in a fresh context: yes
Web access: yes (record lookup run in this phase; sources read from the copies downloaded in this run)

## 1. Sources

Record lookup: 12 records match, 6 JACoW DOIs are not in the registry used (confirmed from the proceedings PDFs), and C-008 has no identifier (confirmed from its PDF).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Wang et al., arXiv:2411.01754v1 (ref. [42]) | full_text | error | unsupported | 25 MV/m is a simulation design basis and 27.6 MV/m a simulated case, not operated fields; reference file, quotation and synthesis reference list corrected |
| C-016 | Zhou et al., PRAB 29, 104501 (ref. [40]) | abstract | could not open | — | stays unverified |
| C-017 | Harris et al., PRST-AB 14, 053501 (ref. [35]) | abstract | could not open | — | stays unverified |
| C-018 | Sannibale et al., Rev. Sci. Instrum. 90, 033304 (ref. [37]) | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-014, C-015, C-019 (15 sources). C-005 and C-019 (abstracts) were checked against the recorded quotation and not reopened; the others were reopened.

The statements behind the Major findings and Contradicted verdicts were found in the sources: C-001 (blank cavity 30 MV/m and Q0 2.2×10⁹; fourth vertical test reaching 30 MV/m), C-004 (particulates from insertion; in-situ replacement; 18 MV/m and dark current below 1 nA), C-006 (8 MV/m, 20.5 MV/m peak), C-007 (26 MV/m reached, 10 to 14 operated, 20 as a goal), C-008 (20 MV/m CW with cathode in), C-011 (persistent-current hysteresis; filament term dominates in two Nb–Ti correctors), C-014 (Nb–Ti iron-free design).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-04: Fig. 2 Q0 at 30 MV/m | 1.72×10⁹ | 1.73×10⁹ | embedded image re-extracted; end point at pixel row 529, decade 464 px: 10^(10 − (529 − 175)/464) | yes |
| I-1: field where the curve passes 2.4×10⁹ | about 18 MV/m | 18 | points 2.45×10⁹ at 17.1 and 2.37×10⁹ at 18.5 MV/m | yes |
| I-1: ratio | 1.40 (40%) | 1.40 | 2.4 / 1.72 | yes |
| I-1, B-03: dynamic loads | 10.4 W, 14.5 W | 10.40 W, 14.52 W | 2π × 185.7e6 × 21.4 / Q0 | yes |
| B-04: C-001 Fig. 5 at 30 MV/m | about 1.7×10⁹ | 1.7×10⁹ | read from a 600 dpi render | yes |
| D-03, I-4: field ratios | 1.46, 1.15 | 1.46, 1.15 | 30 / 20.5; 30 / 26 | yes |
| B-08: later X-rays against baseline bound | about 20 times | at least 20 times | 1 / 0.05 | yes |
| A-03 | 1.20 | 1.20 | 36 / 30 | yes |
| A-01 | 35 to 49 nΩ | 35.2 to 49.7 nΩ | 84.5 / 2.4e9; 84.5 / 1.7e9 | yes |
| Sec. 4: field error | 1.5 to 3 MV/m | 1.5 to 3 | 5% and 10% of 30 | yes |

## 3. Quotations

All 34 claim texts were matched against the paper's text: 33 exact. A-02 was not found mechanically because of a line-break hyphen; checked by hand, verbatim (Sec. I, p. 2). Quotations in the synthesis were checked by eye: one in I-1 ("Q0 was 2.4×10⁹ …") was not the paper's wording and was replaced.

## 4. Consistency

No difference in verdict, severity, confidence or tier between the scrutiny blocks, the synthesis table (34 claims) and `claims.json`. The headline table agrees with the verdicts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Sec. III says the plug was recessed, and the abstract says "design stored energy", which that run had | yes, in I-1 and C-03: the abstract sentence is about full-field operation | none; Major | — |
| B-04 | The cold test had no plug, so the open port and sharp edge (Sec. II, p. 4) need not give the same Q0 | yes, in B-04 and I-1: the paper does not offer this and gives no uncertainty | none; Contradicted, Major | — |
| B-08 | The cavity returned to high field without conditioning and X-rays did not rise | yes, in I-2: a moderate Q0 loss would not prevent return to field | none; Major | — |
| B-09 | The authors report the observation; the higher X-rays came later (Sec. IV) | yes, in I-2: no post-exchange value, field or floor | none; Major | — |
| B-10 | The claim says "detectable", and no conditioning was needed | yes, in B-10: sensitivity is not stated | none; Major | — |
| D-03 | The abstract says copper plug and RF operation, and Fig. 4 compares RF fields only; 30 MV/m exceeds the checked guns | partly | answered with evidence: I-4 now says so. The claim speaks of gun systems, so it still holds only in narrower form; headline, so Major | — |
| D-04 | Each capability was shown in the same module, and the plug positions are stated in Secs. III and IV | yes, in I-3: exchange and flush high field were not shown in sequence | none; Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [42] described as reporting 25 MV/m CW and 27.6 MV/m | described as a dark-current study with no achieved field for Fig. 4; "supports in part"; C-010 corrected | 04_references/ref_42.md, citations.json, 06_synthesis.md | none (no verdict rested on it) | no |
| 2 | Non-verbatim quotation of the abstract in I-1 | replaced with the paper's words | 06_synthesis.md | C-03 | no |
| 3 | Said the paper attributes the 1 mR/h level to the filter failure; the paper gives a sequence | reworded | 06_synthesis.md, 03_scrutiny/group_B.md | B-08 | no |
| 4 | C-001 Fig. 8 points cited without the source text saying no measurable field emission up to 25 MV/m | caveat added | 03_scrutiny/group_B.md, group_C.md, 04_references/ref_24.md | B-09, C-05 | no |
| 5 | C-004 worded as exchange into a cold gun and as exchange coexisting with 18 MV/m | reworded to what the source states | 03_scrutiny/group_B.md, group_D.md | B-05, D-04 | no |
| 6 | 19.5 MV/m called the design value of the NC gun | given as the nominal range | 03_scrutiny/group_D.md | D-05 | no |
| 7 | I-4 did not say that the abstract states copper plug and RF operation | added | 06_synthesis.md | D-03 | no |

The claim registry was not changed. `claims.json` was rebuilt from the registry and the blocks.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the withdrawn statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (the plotted SLAC 22 MV/m), C-017 (the plotted NPS 8.5 MV/m) and C-018 (the plotted LBNL 19.5 MV/m), all under D-02 (Minor). No Contradicted verdict and no Critical severity rests on them. Refs. [30] and [31] were not opened (B-11, Minor).
