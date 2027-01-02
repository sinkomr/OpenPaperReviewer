# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Mak et al. 2019 | metadata | could not open | none | stays unverified; A-01 rests on C-001 |

Valid: C-001 to C-010, C-012, C-013, C-014 (13 sources).

- The record lookup matched 13 entries; C-012 had no identifier at that time. Its DOI was then found through OpenAlex and the abstract read (title and authors agree).
- C-012: the full text was not reached (Wiley PDF 403; PMC page behind reCAPTCHA; Europe PMC XML request failed; arXiv title search: 0 results). The abstract supports the use for G-05 and does not settle C-05.
- Quotations for C-001, C-003, C-005, C-006, C-009 and C-010 matched the stored preprint texts mechanically; C-007 was matched by hand (two-column text layer).
- Abstracts of C-002, C-004, C-008, C-013 and C-014 were fetched again from OpenAlex and carry the statements the review attaches to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-2: resistivity ratio | 6.8 | 6.8 | 25.2²/18850 = 0.0337; 3.05²/1880 = 0.00495 µΩ m | yes |
| E-03: S_normal ratio and readings | 4.1; 2.9 to 12.0 | 4.1 | 12.0/2.9; Fig. 2g re-read | yes |
| E-03: S_normal/ρ | 585 to 356 | 586 to 356 | 2.9/0.00495; 12.0/0.0337 | yes |
| E-03: fixed α0 | about 20, leaving 5 | 19.7, 5.5 | 2.9 × 6.8; 25.2 − 19.7 | yes |
| E-03: effect of reading error | conflict remains | remains | S_normal ratio at most about 4.7; ρ ratio at least about 5.7 with S(0) and PF(0) at their error limits | yes |
| E-03: 2 K inset ratio | about 7.7 | 7.5 to 7.8 | 0.030 to 0.031 over 0.004 | yes |
| E-01, I-1: distance from E_F | 75 kT | 75.4 | kT = 1.72 meV at 20 K; 0.13/0.00172 | yes |
| E-01: Fig. 2e at 0 eV | about −20; peak 123 | same | figure re-read | yes |
| E-01: S ratio and µB | 8.3; 4.6, 2.7, 1.6, 0.7 | 8.3; 4.6, 2.7, 1.6, 0.7 | 25.2/3.05; µ × 13.5 T | yes |
| C-02: FeSb2 | about 230 mW m⁻¹K⁻² | 230 | 2300 µW K⁻² cm⁻¹ × 100 | yes |
| G-02, I-5 | about 0.1 K | 0.098 K | 0.0098 × 20/2 | yes |
| F-02 | 0.6 L0 | 0.59 | σ = 2.02e8 S/m; 58/(σ × 20) = 1.44e-8 | yes |
| A-06 | 7 to 29 times | 7 to 29 | 28,100 to 113,000 over 3,900 cm²/Vs | yes |
| B-02 | slope falls by more than two thirds | 71 % | 2.3 to 0.67 µV/K per T | yes |

## 3. Quotations

All 43 claim texts were matched against the paper text: 40 exact, 3 not found mechanically (D-04, D-06, E-01). All three were checked in the layout text; the differences are hyphens at line ends ("z-component", "non-trivial", "field-induced"). Quoted strings in the phase files that are not in the PDF text are source quotations, abstract text, or shortened first words in the coverage table. One shorthand quotation in `01_checklist_and_references.md` was not verbatim and was reworded.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agreed before this phase (`claims.json` is rebuilt from the blocks). The changes below were applied to all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | The calculated Fermi level may be offset, and canting already creates nodes | yes (no shift is argued; Fig. 2d shows no resolvable node) | none | — |
| E-02 | Note S6 derives the relation | no | verdict lowered (Unsupported to Cannot Evaluate); severity lowered (Critical to Major) | p. 5, "we developed a phenomenological theoretical model to describe this mechanism. (see Note S6 online)". The derivation may exist there, so this finding alone does not show that a headline claim fails; E-01 remains Critical on its own grounds |
| E-03 | The fit uses a separately measured ρ(B) | yes (none is stated; the 2 K curve of Fig. 1c does not resolve it) | none | — |
| G-01 | Field-created nodes enhancing S in a metal is new | yes (the mechanism is not shown to operate) | none; wording on prior reports narrowed | — |
| C-01 | Meant among the compared metals or at low temperature | partly | none (severity stays Critical): Fig. 2j (p. 10) shows the highest plotted power factor, but a comparison with a selection is not a record, and a Contradicted headline claim is Critical | — |
| C-02 | Ranking meant among the materials of Fig. 2j | yes (the sentence says "among all the TE materials") | none | — |
| C-04 | The absolute gain is the largest | yes | none | — |
| D-03 | Nodes follow from symmetry breaking and ref. [8] | yes (regime differs; no node shown) | none | — |
| D-05 | Growth with tilt tracks the nodes | yes | none | — |
| D-06 | The Berry phase is established in ref. [8] | yes (FM state, above the fields used) | none | — |
| E-05 | The paper calls the model a hypothesis at high field | yes (the hypothesis concerns higher fields, not the node count) | none | — |
| F-03 | The wording is "suggests" and Note S5 holds the analysis | partly | severity lowered (Major to Minor); verdict unchanged | p. 7, "suggests dominant electron-electron scattering processes, with full analysis provided in Note S5 online". No headline claim rests on it; the Lorenz deviation (F-02) stands, so a caveat suffices |
| G-02 | A large power factor serves active cooling | yes (noted as not argued in the paper) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 judged Unsupported, Critical, although its derivation is in unsupplied Note S6 | Cannot Evaluate, Major, Medium; I-1 reworded | group_E, synthesis, ref_records, claims.json | E-02 | yes |
| 2 | C-01 block did not address the comparison in Fig. 2j as a reply (a trial lowering to Major was reverted: the validator requires Critical for a Contradicted headline claim) | Reply stated and answered; severity unchanged | group_C, synthesis | C-01 | no |
| 3 | F-03 rated Major for a side observation worded as a suggestion | Minor; I-6 moved to the minor points | group_F, synthesis, claims.json | F-03 | no (severity) |
| 4 | Synthesis and extraction said Fig. 2k's YbMn6Sn6 is ref. [18]'s YMn6Sn6; the legend credits it to "Du et al.", a different attribution | Replaced by the observation that several Fig. 2k authors are not in the reference list | synthesis, extraction | none | no |
| 5 | Ref. [14] recorded as not looked up | Abstract read; entry and dependent text updated | citations.json, group_C, group_G, synthesis, checklist | C-05, G-05 | no |
| 6 | Novelty of an enhancement in a metal asserted without a search | Stated as not searched | group_G, synthesis | G-01 | no |
| 7 | zT maximum: Fig. 1g reaches about 0.010 at 250 K | Note added | group_B, synthesis | B-11 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. [7]): whether it supports the mobility statement quoted in A-01. A-01's verdict rests on C-001, not on it.

Not checked: the published Science Bulletin version, the Supplementary, the full texts of refs. [8] and [14], FeSb2 and TbPtBi, and the individual literature values plotted in Figs. 2j and 2k.
