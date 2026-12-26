# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Damascelli, Hussain, Shen, Rev. Mod. Phys. 75, 473 (2003) | full_text | error | unsupported | The synthesis attached it to "two set-ups cannot show a temperature change" (I-1) and to the size of the cut-off narrowing (I-2); it says neither. Both sentences rewritten; the source is now cited only for matrix elements, the Fermi factor and resolution. Status: corrected. |

Valid: C-001, C-002, C-003, C-004, C-005, C-007 (abstract only), C-008, C-009 (8 sources). All nine records matched by identifier lookup (`verify_citations.py`); all nine recorded quotations were found in the text opened. The quotations of C-002 and C-006 were then replaced with ones closer to the use made of them, also found in the text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, synthesis I-2: 1.5 K widths | 5–10 meV, mean about 7 | 4.8–9.7 meV, mean 7.5 | curves of Fig. 4d,e digitised at 600 dpi; half height above the dip for P1–P10: 8.8, 8.1, 9.7, 8.4, 6.8, 4.8, 5.1, 6.8, 7.1, 9.3 | range yes; mean corrected. Measured from zero the widths are larger (about 8–13 meV) |
| C-03: "7.1 meV is representative" | typical value | P5 is the narrowest on β2 | as above | no: reworded to "lies within the range" |
| C-03, A-02: Fermi function 90–10% width | about 6 and 0.6 meV | 6.05 and 0.57 meV | 4.39 × 0.08617 meV/K × 16 K or 1.5 K | yes |
| C-03: cut-off share of 10 to 7 meV | "part of a change" | all of it is possible | Lorentzian at EF (14 meV) × Fermi function, 1 meV Gaussian: 9.7 meV at 16 K, 7.3 meV at 1.5 K | understated: reworded, model stated |
| B-07 (random) | 2.5, 3.8, 8.0, 9.1 me | 2.44, 3.74, 8.16, 9.25 me | 7.62 × kF / vF | yes, within reading error |
| A-03, B-01 (random) | 0.762 Å^-1 | 0.762 Å^-1 | 0.5123 × sqrt(6.994 − 4.781) | yes |
| A-01 (random) | ratio about 6e4, 4.8 orders | 5.7e4, 4.76 | 0.4 / 7e-6, from the values read in Phase 0 | yes (the readings themselves were not repeated) |
| B-01 (random): Γ–Z distance beyond reach | Z lies beyond 0.76 Å^-1 | 0.985 Å^-1 | π / 3.19 | yes |

Figure check for E-04: Fig. 5d re-rendered at 300 dpi with four-fold contrast shows no feature near -70 meV in any of the seven cuts.

## 3. Quotations

All 29 claim texts were matched by `build_claims.py` against the plain text: 26 exact, 3 as words only (B-04, C-05, E-03), 0 not found. The three were compared by eye with the text and are verbatim. Quoted phrases used in the D-04 block were checked against p. 7 and the abstract.

## 4. Consistency

Before the corrections no difference was reported between blocks, synthesis table and `claims.json`. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | Peak height over background is independent of the arbitrary unit and is much larger at 1.5 K; P1 is at the same momentum as Cut1 of Fig. 3c. | partly (narrowing raises height) | answered with evidence in the block and I-1; verdict and severity kept: height over background is not spectral weight, depends on cleave and analyser, and P6 shows only a small peak | — |
| C-03 (Major) | The narrowing is visible; Sec. 2 discloses both set-ups; the cut-off is itself a temperature effect. | partly | wording corrected (the question is what reflects the electronic states, not "temperature"); severity kept: the conclusions go on to treat the whole difference as sharpening of the states, so the disclosure does not reduce it | — |
| D-04 (Major) | "One" refers to a "flat-band-like feature"; p. 7 says the "overall flat-band-like FB1 feature" is confined to the region around Γ–X, and Cut5–Cut7 of Fig. 5d show no flat appearance. | no | verdict lowered: Partially Supported / Major to Supported; the relation of FB1a to the hole-like band is now a note | Sec. 3, p. 7, second paragraph on FB1, and Fig. 5d: the claim is about the flat-band-like feature, and that is specific to Γ–X |
| E-04 (Major) | Both high-symmetry directions show FB2; the cuts of Figs. 3a and 5d use the other polarisation, so matrix elements can hide it. | yes, in the E-04 block | none; no passage says that other cuts were measured in the Fig. 6 geometry, so "all" is not shown | — |
| F-03 (Major) | The sentence says only "support"; p. 7 takes renormalisation from [18, 25]; C-05 finds no reconstruction on cooling. | partly | answered in the block; severity kept: no temperature is stated for Figs. 5 and 6, and the 1.5 K window (Fig. 4b) does not reach either feature | — |

Severity re-rated on the rubric's tests: C-02 Critical (headline claim, not established); C-03, E-04, F-03 Major (headline claims that stand only in narrower form); D-04 no severity.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 judged against "no state exists elsewhere", which the claim's subject does not say | Supported, with the open question kept as a note; main problem I-4 removed, I-5 renumbered | group_D.md, 06_synthesis.md, claims.json, 05_methods.md | D-04 | yes: Partially Supported / Major to Supported |
| 2 | C-006 cited for statements it does not make | Sentences rewritten | 06_synthesis.md, group_C.md, citations.json | C-02, C-03 | no |
| 3 | "Only part of the sharpening can be read as a temperature effect": the cut-off narrowing is a temperature effect and could account for the whole change | Reworded; model calculation given | 06_synthesis.md, group_C.md | C-03 | no |
| 4 | 7.1 meV called representative | Widths listed as a range; P5 noted as narrowest on β2; measurement rule stated | group_C.md, 06_synthesis.md, 05_methods.md | C-03 | no |
| 5 | [25]'s measured band position (maximum near -50 meV) not reported, though it bears on the FB1 comparison and on the novelty of FB2 | Added | group_D.md, group_E.md, ref_25.md, 06_synthesis.md, citations.json | D-02, E-01, E-02 | no |
| 6 | F-03 reasoning implied that a bulk band top could not be correlation-renormalised | Reworded; reply added | group_F.md | F-03 | no |
| 7 | [14] described as not concerning FeSb2 at all | It names FeSb2 in passing | ref_14.md | C-06 | no |
| 8 | Citation verification marked partial because of paper references the review does not rely on | Set to all; the unread references stay listed in the limits | 06_synthesis.md, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it does not make.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 was read as an abstract only; it supports the remark on curvature and second-derivative methods (methods, Topic 4), on which no Critical or Major finding rests.
