# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review files, the paper and the downloaded sources)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Yang et al., arXiv:2512.00972 | full_text | error | unsupported | The layer-local nodal-line statement is not in the source (no discussion of nodal lines): restated as the review's inference in C-11 and I-3. Spin texture and G-type statements are supported |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources).

Method: record lookup with `verify_citations.py` (10 of 10 match; the C-002 title differs between v2, which was read, and the current v3). Each recorded quotation was matched against the source text (C-006 and C-007 against the abstract served by OpenAlex). The statements attached to C-001, C-002, C-003, C-004, C-005, C-009 and C-010 were checked in the texts.

Every outside source the review relies on has an entry. References [20], [22] and [53] of the paper appear only as the paper's own citations; no finding rests on what they say. Remarks made from general field knowledge (for example in E-01 that mirror-protected lines are known elsewhere, and in B-06 that other d-wave candidates exist) carry no source and no verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, D-04 | c about 8.5 Å | 8.50 Å | (004) at 2θ 42.5°: d = 1.5406/(2 sin 21.25°) = 2.125 Å; c = 4d (Cu Kα assumed) | yes |
| D-04, I-4 | π/c = 0.37, 2π/c = 0.75 Å⁻¹ | 0.370, 0.739 (0.747 with c = 8.41) | π/8.50; 2π/8.50; 2π/8.41 | yes |
| D-04 | Z/T lines at kz = 0.75; dashed box ±0.77 by ±0.75 | same | read on Fig. 12; π/a = π/4.038 = 0.778 Å⁻¹ | yes |
| D-04 | Fig. 13a and 13b differ | differ | panels viewed: 13b has a hole-like band reaching about EF at the centre; 13a does not | yes |
| D-02 | ky at least about 5.8 π/a at 81 eV | 5.75 π/a | Ekin = 81 - 4.5 - 0.3 = 76.2 eV; k = sqrt(76.2/3.81) = 4.47 Å⁻¹; π/a = 0.778 | yes |
| D-02 | 4.0 π/a needs Ekin + V0 = 36.9 eV | 36.9 eV | 3.81 × (4π/4.038)² | yes |
| C-04, C-07, I-2 | crossings -0.14 to -0.17 and -0.35 to -0.47 eV | -0.14 to -0.17; -0.34 to -0.46 | Fig. 5b,c star pixels, shear slope 0.33, 225 px/eV at 150 dpi | yes, within ±0.02 eV |
| C-04, I-2 | spinless SOC gap about 7 meV | about 6-7 meV | Fig. 10c,e: -0.160 to -0.167 eV | yes |
| A-01 | c(magnetic)/2 = 8.41 Å | 8.41 Å | 16.8181/2 [C-001] | yes |

## 3. Quotations

All 29 claim texts were matched with `build_claims.py --paper`: 26 exact, 1 (E-02) apart from symbols, 2 not found (B-01, C-02). Both are non-headline, Supported claims. B-01 differs only by a hyphen lost in extraction ("firstprinciples"); C-02 is broken by inline mathematics. Both were checked by eye against the extracted text and are verbatim.

## 4. Consistency

Verdicts, severities and confidences agree between the scrutiny blocks, the synthesis table and `claims.json`, which was rebuilt from the registry and blocks.

## 5. Defence pass

For headline claims judged Partially Supported the rubric fixes the severity at Major, so the question was whether the verdict should rise to Supported.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Spin-ARPES on two symmetry-related cuts shows the d-wave texture, as in [26]; neutron data come from other samples | yes (B-05, I-1): a surface probe does not fix the stacking | none | — |
| C-04 | Crossings appear on ten cuts at the calculated momenta and energies | yes (C-04, I-2): visible crossings are credited; no fits, gap bound or full loop. The spinless lines are stated by the paper to gap under SOC, so the resolution remark bears on showing a crossing, not on contradicting theory | none | — |
| C-05 | A band keeps its spin along its dispersion, so near-EF signs label the crossings | yes (C-05, strongest reading): the label at -0.35 to -0.47 eV still comes from DFT | none | — |
| C-09 | The claim is the discovery in this compound, not of the concept | yes (C-09, I-3): narrowed to a first photoemission study; prior theory uncited | none | — |
| C-11 | "Exclusive" is meant relative to ferromagnets, conventional antiferromagnets and TMDs (Sec. III) | partly: Sec. III contrasts these but gives no classification | attribution to [C-002] corrected; verdict and severity kept | — |
| D-04 | Fig. 12b already shows quasi-2D behaviour, so Fig. 13 is redundant | yes (D-06, I-4). Fig. 12b is at EF only; no valid comparison remains at the nodal energies, which D-05 needs | none; Major kept | — |
| D-05 | Near-EF bands are flat in kz and DFT gives weak coupling, so the loops are 2D | yes (D-05): inferred, not measured on the loops | none | — |

No verdict or severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Both sources post-date the paper" and C-002 listed as later than the paper; v1 is dated 30 November 2025, the paper 6 January 2026 | Dates stated; C-002 added to relevant work not cited | 06_synthesis.md, 01_checklist_and_references.md, citations.json | B-05 | no |
| 2 | A layer-local version of the nodal lines attributed to C-002 | Stated as the review's inference | 06_synthesis.md, 03_scrutiny/group_C.md, claims.json, citations.json | C-11 | no |
| 3 | G-type order in KV2Se2O attributed to work cited in C-001 and C-002; only C-002 states it | Attribution narrowed; "forbids" to "would forbid" | 03_scrutiny/group_B.md, 04_references/ref_27.md, claims.json | B-06 | no |
| 4 | C-009 called independent; it is later than the paper and cites it | Wording changed | 06_synthesis.md, 03_scrutiny/group_C.md, 05_methods.md, claims.json, citations.json | C-02, C-03 | no |
| 5 | C-002 has a newer version (v3, softer title and wording) | Noted; reference title updated | 06_synthesis.md, citations.json | B-05 | no |
| 6 | Citation verification recorded as partial although every source in the table was opened | Set to all | 06_synthesis.md, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked above as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: [26], [27], C-004 and C-010 were read as preprints, and C-006 and C-007 as abstracts.
