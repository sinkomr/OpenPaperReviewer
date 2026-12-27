# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error. Could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Wang et al. 2016, Ir2P | none | could not open | — | Kept, marked unverified. A permission check refused the fetch and, by instruction, the paper was not sought another way (not attempted in this phase either). No verdict or severity rests on it. |
| C-004 | McCarroll et al. 1969 | metadata | could not open | — | E-04 stays Cannot Evaluate |
| C-005 | Grossmann et al. 1995 | metadata | could not open | — | E-04 stays Cannot Evaluate |
| C-008 | Major et al. 2020 | abstract | could not open (full text) | — | Abstract does not state the specific requirement; stays unverified |

Valid: C-001, C-002 (quotations found in the preprint texts Phase 4 read), C-006, C-007, C-009 (abstracts read in this phase from their OpenAlex records) (5 sources).

Record lookup: all 9 entries of `citations.json` and all 19 references of the paper match (for C-006 and C-009 the script could not compare the title text automatically in the citations table; it agrees by eye).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1 satellite ratio | a = 3.83 ± 0.04 Å | 3.83 (3.79–3.86) | 2π / (2.672/(√2 + 0.213 ± 0.015)) | yes |
| B-05, I-1 LEED radii | 4.1–4.2 Å | 4.07–4.15 | 2π/(295/191), 2π/(295/195); radius rechecked on the page image (about 287–303 px) | yes |
| B-03/I-2 Ir content | 0.87 per Ir(111) atom | 0.866 | (2/3.85²) / (1/(√3/2 · 2.715²)) | yes |
| B-06 matrix | 4.96, 3.85 Å, 117°, det −2.67 | same | vectors in the 120° basis; 60° basis gives 3.85, 4.96 Å, 63° | yes |
| B-06 corrected matrix | square 3.85 Å, det 2.32 | 3.848, 3.848 Å, 90.3° | same | yes |
| B-07 | +0.05 %, −0.92 %, area −0.88 % | same | 5.448/5.445; 19.07/19.25; 102.85/(7 × 3.85²) | yes |
| B-08 | 1.89 nm supercell; 1.75 nm unstrained | 1.89; 1.75 (1.72 with a = 3.85) | 102.85/5.448; 2π/(G − √2·2π/a) | yes |
| C-04 | 3.46 | 3.46 | (2/3.84²)/(1/(4.70 × 5.43)) | yes |
| A-02 | ratio 1.7 with two P | 1.73 | 3.46/2 | yes |
| D-02 | k_z 3.34–4.57 Å⁻¹, 0.43 of period | same | 0.512·√(hν − 4.5 + 12); period 2.834 | yes (wording "most bulk dispersion" softened) |
| D-07 | offset 0.70 eV | 0.65–0.70 | guide apexes in Fig. 3(a) and (c) | yes |

C-05's integrated area ratio (about 2.5) was not recomputed; it carries no Critical or Major finding.

## 3. Quotations

All 39 claim texts were matched by `build_claims.py`: 38 exact, 1 (A-01) as words only, because of symbols; A-01 read against page 3 and correct. Quoted strings in phases 1–6 were matched against the paper text. One was not verbatim (synthesis: "cone-like, reminiscent of graphene") and was corrected. The others not matched are figure labels ("0.5 ML", "1 ML", "monolayer P/Ir(111)"), source wording ("skewed-square"), a checklist label and the registry's elided A-01 text.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks and synthesis table before the changes below; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | LEED, two P environments, STM stripes, P/Ir(100) and a relaxed model agree; Ir spots vanish; a pure P lattice is implausible | yes (B-03, B-04, B-11, I-1): none locates Ir or tests alternatives | none | — |
| B-05 | The period matches bulk Ir, and the moiré satellites agree with it | yes (B-05): that fixes a period under the moiré model, not an Ir sheet | none | — |
| C-07 | Continuous conversion in Fig. 2(b); the final line has the precursor's shape and position | yes (C-07): local environment only | none | — |
| C-08 | Two-step deposition plus annealing closes the cycle | yes (C-08): no diffraction after annealing, no re-deposition | none | — |
| D-03 | "within the experimental resolution appear to reach" E_F, "semimetal-like"; Fig. 3(b) has intensity at E_F | partly: the Fig. 3(b) map was not addressed, and a Fermi-surface map was asked for although one is shown | answered with evidence; request reworded in D-03, I-3 and section 8 | — |
| D-05 | Ir 5d projections reproduce the polarization trends | yes (D-05): no P or layer weights to compare | none | — |
| D-07 | The paper states the offset and claims only relative separations | no | severity lowered, Major to Minor | p. 9, "A rigid energy offset is observed … Nevertheless, the relative energy separations and dispersions of the principal features are largely preserved". The offset is stated (rubric rule on stated limitations), the upper bands have counterparts, and the conclusion that ARPES shows hole-like bands approaching E_F does not depend on the offset. What the calculation does not show about Ir 5d dominance is rated separately in D-05. |
| E-02 | Introduction's analogues show the mechanism is general; this is a new instance | yes (E-02): one system, no property compared | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 rated Major although the paper states the offset | Severity Minor; summary and basis revised; I-4 rests on D-05 | group_D, synthesis | D-07 | no (severity only) |
| 2 | A Fermi-surface map was requested; Fig. 3(b) already shows the E_F map | Map discussed; request changed to EDC/MDC analysis | group_D, synthesis | D-03 | no |
| 3 | [15] recorded as unread; its abstract is available | Abstract read; C-006 confirmed for the [Ir2P2] network only | citations, ref_15, group_E, synthesis | E-05 | no |
| 4 | C-007, C-009 unverified; abstracts available | Marked confirmed at abstract level; C-009 cited for unfolding only | citations, checklist, methods, group_B, group_D, synthesis | B-08, D-07 | no |
| 5 | Misquotation of p. 8 in the synthesis | Quoted verbatim | synthesis | D-04 | no |
| 6 | "enough to reveal most bulk dispersion" overstated a 0.43-period k_z range | Softened | group_D | D-02 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-003 (Ir2P): that bulk Ir2P is antifluorite and would contain the trilayer motif, and has Ir 5d and P 3p states at E_F (B-03, D-05, E-02, I-1). Not opened because a permission check refused the fetch.
- C-004, C-005 (refs [6], [7]): E-04, Cannot Evaluate.
- C-008: that listed fit parameters are standard practice (methods Topic 3, checklist P-15); this is the review's own judgement.
