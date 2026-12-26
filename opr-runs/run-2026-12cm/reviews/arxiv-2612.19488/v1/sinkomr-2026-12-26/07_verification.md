# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Wu et al. 2023 (read as arXiv:2309.02299v1) | full_text | error | unsupported | patched; F-03 re-judged |

Valid: C-001, C-002, C-004, C-005, C-007, C-008 (6 sources). The record lookup (verify_citations.py) matched all seven entries.

How the others were checked:

- C-001, C-007: recorded quotations found mechanically in the downloaded arXiv text.
- C-008: the recorded quotation showed only hydrogen exposure, not an electrical readout. It was replaced by a sentence from the same preprint that reports the current measurement.
- C-002, C-004: re-opened in PubMed Central through a fetch helper; quotations returned as recorded. For C-002 the helper read the first 100,000 of 277,534 characters, which contained all the quoted passages. The C-004 quotation was changed to the sentence on d.c. voltage, the point it is cited for.
- C-005: abstract of arXiv:1507.07742 re-opened; published version not opened.

References of the paper named in the triage as not read (4, 19, 32 and others) support no statement of the review and have no entry in the citations table. Checklist benchmarks marked "unverified judgement" are not sources.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 gap | 15.7 points | 15.71 | 94.17 − 78.46; Fig. 4c and text | yes |
| D-02 continuous increments | 88.0 % | 88.01 (9.55 above baseline) | 88.01 − 78.46 | yes |
| D-02 / Table S5 | 80.6 % at old cutoff | 80.62 | Table S5 | yes |
| D-02 M0 detection, Final | under 30 % | about 15 to 29 % | read from fig. S24b | yes |
| E-01 lattice stretch | 3.6 %, 0.4 nm on 10 nm | 3.60 %, 0.36 nm | (4.03 − 3.89)/3.89; × 10 nm | yes |
| E-01 pressure ratio | about 50 times below | 50 to 75 | 20/0.4; 30/0.4 | yes |
| E-01 changes | about 1.3–3.2 nm | 3.2, 1.5, 1.4, 1.3, 1.3 | Fig. 5a labels: 3.0→6.2→4.7; 1.7→1.7→3.1; 3.8→5.1→3.8 | yes |
| D-01 pooled accuracy | 94.0 % | 94.0 | (13642/14160 + 5416/5904)/2 | yes |
| A-03 rate | 0.547 Hz | 0.547 | 8287/15151.22 | yes |
| A-04 resistor | 0.65 G0 | 0.645 | (1/20000 S)/7.748e-5 S | yes |
| D-07 fractions | 84.03, 84.72, 6.25 % | same | 121, 122, 9 of 144 | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text with build_claims.py: 37 exact, 2 as words only (B-04, D-09), 1 not found (B-05). All three were checked by hand and are verbatim; B-05 is broken by a line-end hyphen. The quotations behind D-02 and E-01 (Methods S5.4 and S6.2) were checked against the text.

## 4. Consistency

No claim differed between its block and the synthesis table before the corrections. claims.json was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Major) | The baseline has mean, change, slope, spread, drift and history; continuous increments with no stated noise normalization already reach 88.0 %; alarm model M0, which includes the rectified change, still detects under 30 %. | partly: the two last points were missing | replies and their limits added to the block, synthesis and methods; verdict and severity kept | — |
| E-01 (was Partially Supported, Major) | The abstract sentence names no cause; the paper calls the result projected morphology and says the images do not establish a hydrogen-specific mechanism. | the Methods caveat was noted, but not weighed against the severity rule | verdict raised to Supported, severity removed; beam control kept as a caveat in the block and as a note in the synthesis | Introduction ("projected junction morphology"); Results, p. 20 (projected morphology; geometry, phase and dominant contacts undetermined); Methods S6.2, p. 80 ("do not by themselves establish a hydrogen-specific atomic rearrangement mechanism"); Discussion, pp. 22–23 (no event-by-event correspondence) |

D-02, re-rated on the rubric's tests: the 94.2 % against 78.5 % comparison is in the abstract, the paper does not state that the baseline is unmatched, and reading it as activity against conductance level needs evidence the paper lacks (a matched baseline). The claim survives in narrower form, so Major. This is the closest call of the review: a reader who takes the abstract to mean only "this linear decoder" would rate it Minor or Supported. The benchmark for a matched baseline is unverified judgement, hence Medium confidence.

E-01, re-rated: the claim as written is what the three images show, and no other claim depends on it (E-03 rests on E-02). A headline claim judged Partially Supported would have to be Major, which the paper's own caveat does not warrant. Why the conclusion survives: the electrical results (B-01, C-01, D-01) do not use the TEM images. The Results' words "recovery" and "after exposure" lean towards a hydrogen effect; the block says they should not be read as showing one.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Reference 41 was said to show bias acting only in rupture, with link growth purely thermal. Sec. 3.2 of the preprint also shows a link widening under bias below 30 mV. | Source statement, deep-dive and synthesis rewritten; C-006 marked corrected. | 03_scrutiny/group_F.md, 04_references/ref_41.md, 06_synthesis.md, citations.json | F-03 | yes: Partially Supported (Minor) to Supported |
| 2 | E-01 severity did not follow the rule for limitations the paper states. | Verdict Supported; TEM point moved to a note. | 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md | E-01 | yes: Partially Supported (Major) to Supported |
| 3 | D-02 omitted the authors' replies and could be read as blaming noise referencing for the whole gap; the signs of the decoder cohorts were not flagged as unshown. | Block, synthesis I-1 and methods Topic 3 revised. | 03_scrutiny/group_D.md, 05_methods.md, 06_synthesis.md | D-02 | no |
| 4 | Checklist P-14 listed E-01. | Removed. | 05_methods.md | E-01 | no |
| 5 | C-008 quotation did not show an electrical readout; C-004 quotation did not show d.c. bias. | Quotations replaced. | citations.json, 04_references/ref_20.md, ref_39.md | F-04, A-06 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the wrong reading of C-006.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: C-005 was read as an abstract, C-006 as a preprint, and C-002 and C-004 through a fetch helper.
