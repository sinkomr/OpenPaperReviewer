# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Ref. [26], Early et al., PRB 50, 9409 | metadata | could not open | — | stays unverified; E-04 rests on the paper's reference list, and the C-05 use of [26] is marked not opened |
| C-008 | Ref. [9], Golubov et al., RMP 76, 411 | metadata | could not open | — | stays unverified; E-01 rests on C-002 and the reviewer's derivation |
| C-009 | Publisher correction to ref. [8] | metadata | could not open (record only) | — | entry added (it was cited in Phase 1 without one); no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All nine records match on lookup. For C-001 the passages on fractional steps, thermal cycling, annealing and parallel junctions were reread; for C-002, Eq. 70 and the text after it; for C-003 to C-006 the recorded quotation was found in the downloaded text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-06, I-3 | Jc 5.5, 6.3, 218 A/cm²; 35-40-fold | 5.48, 6.31, 218; 34.5-39.8 | 60 µA/1095 µm², 37/586, 920/422; 218/6.31, 218/5.48 | yes (F-06 summary said "40-fold", now "35-40-fold") |
| F-06 | p ≈ 0.122-0.125 against 0.117-0.118 | 0.1217-0.1254; 0.1168-0.1184 | 0.16 − √((1 − Tc/91)/82.6) for Tc = 80, 82, 77, 78 K | yes |
| F-06 | 12 other devices with hf/2e | 12 | count of ED Table 2 rows other than A1, A2 | yes |
| D-05, I-2 | 1/2…5/2 of hf/3e = 1/3…5/3 of hf/2e | same | (m/2)(hf/3e) = (m/3)(hf/2e) | yes |
| A-05, B-01 | hf/3e = 20.40 µV at 14.8 GHz; 2% excess | 20.40; 1.02 × 20.40 = 20.81 µV | (h/e) × 14.8 GHz / 3 | yes |
| C-02 | 70 K is 91% of 77 K | 90.9% | 70/77 | yes |
| D-03 | input about ±150 µA against about ±13 µA in Fig. 4c | ±150 (ED Fig. 4d,e); ±15 (Fig. 4c) | axis reading at 300 dpi | no for Fig. 4c; corrected to ±15 µA |

## 3. Quotations

All 37 claim texts were matched against the paper text by program: 28 exact, 6 as words only (B-06, C-02, D-03, E-01, E-02, E-03), 3 not found (A-01, A-04, B-01). The nine were checked by hand and are verbatim; the misses come from a figure caption splitting A-01, a superscript in A-04 and symbols in B-01. Claim locations were compared with PDF page numbers: A-01, A-02, B-02, B-05, D-07 and D-08 were one page off and were corrected. The quotation from [25] is verbatim in the downloaded text.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` before the defence pass. After the B-02 change, `claims.json` was rebuilt from the blocks and the synthesis table updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Major) | A "unit" of hf/3e is a ladder with no hf/2e step; [25] has thirds beside hf/2e steps, a different thing | partly | severity lowered to Minor; verdict kept | p. 5 ("unusual unit of hf/3e") and Fig. 2g, p. 7 (no hf/2e peak): the novelty of the ladder stands, and only a caveat naming the earlier hf/3e-voltage steps in [25] is needed |
| D-05 | A thirds reading cannot explain why 1/3, hf/2e and 5/3 are absent before annealing | partly (3/2 faint) | answered with evidence: that bears on F-01, not on whether the annealed voltages discriminate | — |
| D-06 | After −1 mA annealing the asymmetric steps stay on the hf/3e grid (Fig. 4b, c, p. 11) | no | answered in the block and I-2; synthesis wording narrowed; verdict and severity kept, since the 1.5 mA data do not decide the unit and a headline claim standing only in narrower form is Major | — |
| F-01 | No hf/2e step, stable over cool-downs and temperature, two devices; the abstract says "indicating" | yes (I-1) | none: these support an effective 3e response, not the tunneling charge | — |
| F-02 | "Standard" junctions lock only on integers, so no network of them gives hf/3e | partly | answered: parallel paths with trapped flux give fractions from such elements | — |
| F-06 | Low Jc may follow from underdoping itself | no | answered: not shown in the paper, and no Jc is given for the 80-82 K devices | — |
| F-07 | A closing outlook on competing orders | yes (F-06) | none: it is stated as a finding of the observations and no charge order is measured | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Major | Minor; moved from I-1 to the minor points; novelty removed from the I-1 title | group_B.md, 06_synthesis.md, claims.json | B-02 | no (severity only) |
| 2 | Fig. 4c drive read as ±13 µA | ±15 µA | group_D.md, 06_synthesis.md | D-03 | no |
| 3 | Fig. 4b,c (spacing kept after −1 mA) not addressed; synthesis limited the abstract to three dependences without saying so | added and wording narrowed | group_D.md, 06_synthesis.md | D-06 | no |
| 4 | Replies to D-05, F-02, F-06 not stated | added | group_D.md, group_F.md, 06_synthesis.md | D-05, F-02, F-06 | no |
| 5 | [25]'s explanation stated as a firm attribution in the summary; the source hedges | "suggests" | 06_synthesis.md | F-01 | no |
| 6 | E-01 did not mention that C-002 itself writes sin(φ/2) as shorthand | noted | group_E.md, citations.json | E-01 | no |
| 7 | Publisher correction cited without a citations entry, and its content described as not affecting the claims although not opened | C-009 added, wording fixed | 01_checklist_and_references.md, citations.json, 06_synthesis.md | none | no |
| 8 | Six claim locations one page off | corrected | 02_claims_registry.md, group_B.md, group_D.md, claims.json | A-01, A-02, B-02, B-05, D-07, D-08 | no |
| 9 | "40-fold" in the F-06 summary | "35-40-fold" | group_F.md, claims.json | F-06 | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [26] (C-007): that it concerns grain-boundary junctions, taken from its title, and whether it supports the trapped-flux comparison (C-05). [9] (C-008): whether it supports the paper's statement in E-01. Publisher correction to [8] (C-009): nothing rests on it.
