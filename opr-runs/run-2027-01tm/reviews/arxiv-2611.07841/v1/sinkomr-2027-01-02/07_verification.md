# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by `verify_citations.py`; source texts re-read from the copies downloaded earlier in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Li et al., ZrTe5 | full_text (preprint) | error | unsupported (one sentence) | E-03 statement about a T-dependent relaxation time patched; verdict stands |
| C-007 | Goswami, Pixley, Das Sarma | abstract | error | unsupported (condition omitted) | "quantum limit" added in E-06, I-1 and the checklist; E-06 does not lean on it |
| C-016 to C-026 | Paper references [19], [21], [36], [42], [43], [56], [63], [66]–[68]; Novoselov benchmark | metadata | could not open (records only; not read) | — | entries added as unverified; no Critical finding or Contradicted verdict rests on them |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (13 sources). The quotations for C-003 and C-015 did not match mechanically (two-column layout) and were matched by eye.

Records: 26 of 26 match after giving C-006 and C-008 their publisher DOIs (their arXiv identifiers carry the preprint year). [56] (C-021) carries a publisher correction.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 slope ratio | 1.4 ± 0.2 | 1.48 | markers re-digitized: −0.070 (3–5 T), −0.104 %/T (7–9 T) | yes |
| D-04 power law 4–9 T | about 1.5 | 1.55 | least squares with offset | yes |
| D-04 residuals | two logs three times better | 2.9 | rms 0.016 % against 0.0054 % | yes |
| D-04 σ(0) | 387 Ω against 404 Ω | 386.8; 404 | 1/2.585 mS; Fig. 2 | yes |
| E-03 T0 and curve | 10.3 K; 0.84, 0.32 | 10.34; 0.837, 0.321 | T0 = μ/(πk_B) | yes |
| E-04 fall | 6 to 9 | 6.25 to 9.1 | 1/0.16, 1/0.11 | yes |
| E-05 Fermi energy | about 0.4 eV, over 100 × | 0.396 eV, 141 × | F ≈ 119.5 T, n = 4eF/h, E_F = ħv√(πn) | yes |
| B-02 thickness | 4 planes, 1.4 nm | 14.0 Å | 4 × 3.51 Å | yes |
| B-02 half-dose case | 7 planes, 2.5 nm | 8 planes, 2.8 nm | a plane at half the dose gives 4 / 0.5 = 8 | **no, corrected** |
| B-04 in-plane angles | 24°, 49° forbidden | 23.9°, 48.9° | d = 3.72, 1.86 Å at Cu Kα1 | yes |
| E-06 current jetting | μB below about 0.3 | up to about 2 (2D); 0.24 to 0.73 (3D) | μ = 1/(n e Rs); the 0.3 did not follow from quantum mobilities | **no, corrected**; conclusion holds (onset μB 5–10) |
| C-09 signal size | below 1 nΩ; μ about 280 | 0.37 nΩ; 275 | 4·404·exp(−29.1) | yes |
| D-03 / I-1 | four times larger | 4.2 | 2.15 / 0.51 | yes |

## 3. Quotations

All 39 claim texts were compared with `paper.txt`: 33 exact. A-03, B-01, B-04, B-05, C-03 and D-03 did not match mechanically because of symbols, line and page breaks; their passages were found and read by eye, with no wording difference seen. A-03's passage was located through the paper's text on p. 3. Source quotations: see section 1.

## 4. Consistency

No difference in verdict, severity or confidence between the blocks, the synthesis table and `claims.json`. `Blocked by` was used on C-12, E-03, E-05, E-06 and E-07, each of which also fails on its own grounds; the rubric reserves it for claims that fail only for that reason, so it was removed. The registry's dependencies are unchanged.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (Critical) | §4 says this is not proof, only a "signature", as other work does | yes: E-06, F-03. The features that would make it a signature are missing or do not discriminate | none. Whether "consistent with" counts as a narrower form is a judgement | — |
| E-07 (Critical) | It stands or falls with E-06; SiC insulates, so graphene conducts | yes: E-07, C-02 | none | — |
| D-04 (Major) | Two contributions explain the shape; or a linear background plus B² | first yes; second added | answered with evidence | — |
| E-03 (Major) | §3.2 mentions a residual contribution | yes; abstract and §4 drop it | none | — |
| E-05 (Major) | μ is just a fit parameter; the anomaly carriers may be a small pocket, not the SdH carriers | partly: the label still contradicts the cited model, and no such pocket is shown | summary narrowed to graphene carriers | — |
| B-02 (Major) | Fourfold dose, streaky RHEED, stronger Sr peaks; monolayer may self-limit, so the film may be thicker | yes, with the dose assumption now stated both ways | wording corrected | — |
| B-04 (Major) | A thin film relaxes the selection rule | yes: a few layers do not explain the intensity growth, and would not be bulk | none | — |
| C-02 (Major) | The thicker-Sr sample is more resistive, so Sr does not short graphene | yes: C-02 | none | — |
| C-12 (Major) | The sentence says "may", and §3.2 names defects | not fully | added to block and I-7; severity kept because the abstract drops the alternative | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | T-dependent relaxation time attributed to C-001 as an assumption | Reworded | group_E, citations | E-03 | no |
| 2 | Quantum-limit condition of C-007 omitted | Added | group_E, synthesis, checklist, citations | E-06 | no |
| 3 | μB bound of 0.3 | Replaced by transport estimate | group_E | E-06 | no |
| 4 | Half-dose thickness 7 planes | 8 planes, 2.8 nm | group_B, synthesis | B-02 | no |
| 5 | C-006 cited for a field shape that is an inference | Marked as inference; linear-plus-B² reply added | group_D | D-04 | no |
| 6 | `Blocked by` misapplied | Removed | group_C, group_E | C-12, E-03, E-05, E-06, E-07 | no |
| 7 | Sources named without a table entry | C-016 to C-026 added | citations, synthesis | — | no |
| 8 | C-12 omitted that §3.2 names defects | Added | group_C, synthesis | C-12 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [19] (A-01, Supported on the standard dimensional argument); [21], [63] (D-06, Cannot Evaluate); [36] (A-03); [42], [43] (named in B-04, nothing rests on them); [56] (background); [66]–[68] (F-03, named as not opened); Novoselov (checklist benchmark). The supporting information of [16] was not read.
