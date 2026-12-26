# Verification log

Done in a fresh context: yes
Web access: yes (link.springer.com was refused by the network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Tomita et al. 2016 | metadata | could not open | — | kept as unverified; statements reworded to rest on the title alone |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008 (7 sources). `verify_citations.py`: 8 of 8 records match; no notice was reported. C-001 (eqs. 1-4), C-002 (Table II) and the abstracts of C-004 and C-008 were opened in this run; C-005, C-006 and C-007 were downloaded and searched.

No cited work among C-005, C-006 and C-007 was found by text search to state what share of system cost the electronics take, as A-06 says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-03 | resonances span about 180 MHz; at most 125 MHz with both sidebands | 180 MHz; 125 MHz | 5.210 - 5.030 GHz; 2 x 62.5 MHz | yes |
| A-02 | loaded Q 2-5 x 10^4 | 1.7-2.1 x 10^4 (Fig. 7), 5.0-5.3 x 10^4 (Fig. 6) | f0 / width | yes |
| A-02 | internal Q 1-5 x 10^5 | 1.0-5.4 x 10^5 (light off) | Qr / 10^(-depth/20) | yes |
| A-05 | loss/shift ratio 0.4-1 from C-001 eqs. 1-4; Qi about 10^3 | 0.4-1.0 with eq. 2 as printed; 0.22-0.64 if σ2 also carries the gap-reduction term sqrt(2πkT/Δ) exp(-Δ/kT) (that form is from recollection, not a checked source); Qi = 370-1700 either way | ratio x 2.7 x 10^-3 | yes, order of magnitude |
| A-05 | light-on ratios 0.5, 0.16, 0.67 | 0.54, 0.16, 0.71 | change in 1/Qi over fractional shift | yes, to rounding of the figure readings |
| B-06 | about -38 dB | -38.6 dB | 20 log10[1/(π x 2.7 MHz x 10 µs)] | yes |
| B-03, B-04, B-09, A-07 | 10 µs; 29.1 mHz; 64 and 80 slices; 0.80 eV | the same | 1250/125 MHz; 125 MHz/2^32; 16 x 4 and 60/0.75; hc/λ | yes |
| C-04 | centre within 3 kHz, width within 6% | 2 kHz; 6% | 5098.652 - 5098.650 MHz; (102 - 96)/96 | yes |

Figure readings behind Major findings (Figs. 3, 6 and 8, rendered at 300 dpi and viewed) agree with the values used: dip span, one-resonator overlay, and the three phase streams. The exact vector-path values were not re-extracted.

## 3. Quotations

All 28 claim texts were matched against `paper.txt`: 24 exact, 1 as words only (B-09), 3 not found (B-08, D-02, D-06), 0 paraphrased. The four were checked by hand and are verbatim; the match fails on line-end hyphens and a column break.

## 4. Consistency

`build_claims.py` built `claims.json` from the registry and blocks. The synthesis table agrees with the blocks after the change to E-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | Sec. IV-A says offline demodulation is the same operation the logic performs, and states the comparison is for a single resonator | yes, in C-01 (the on-board chain was not what was compared; the abstract states validation without these limits) | none | — |
| C-02 (Major) | The text states that all 15 were resolved; plots were left out for space | yes, in C-02 (asserted, not shown) | none | — |
| C-03 (Major) | The LO can be moved to reach each pixel; Sec. IV-B limits simultaneous reading to the available IF bandwidth | yes, in C-03 (that is sequential and is not shown either) | none | — |
| D-06 (Major) | Sec. IV-C limits the comparison to resonator #5, where the step is unchanged | yes, in D-06; Sec. V states it for the per-pixel response in general | none; heading of I-3 reworded, since the step size of one pixel was tested | — |
| E-01 (Major) | A three-tone demonstration on a cheap board shows viability | yes, in E-01 (no noise or cost); headline claim that stands only in narrower form | none | — |
| E-02 (Major) | It is a hedged outlook, and no result rests on it; Sec. III-B notes one DDS set could serve both purposes | no | severity lowered to Minor | Sec. V ("opening a path toward") and Sec. III-B: the sentence is a prospect, not a result; every conclusion stands with a caveat on bandwidth and DSP use |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated Major for a closing outlook sentence on which nothing depends | Severity Minor; moved from I-4 to the minor points; defence added to the block | 03_scrutiny/group_E.md, 06_synthesis.md | E-02 | no (severity Major to Minor) |
| 2 | "has been proposed before" rested on an unopened paper without saying it was unverified in E-01 | Reworded to what the title says, marked unverified | 03_scrutiny/group_E.md, 06_synthesis.md | E-01 | no |
| 3 | I-3 heading said the claim "is not tested" although pixel 5 was compared | Heading now says it is tested only on the step size of one pixel | 06_synthesis.md | D-06 | no |
| 4 | C-002 cited without its second author | D. Dellavale added | 06_synthesis.md, citations.json | B-02, B-09 | no |
| 5 | The quotations recorded in Phase 4 for C-005 and C-007 spoke to other points than the dedicated hardware of A-06 | `citations.json` quotations include the hardware description | citations.json | A-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Tomita et al.): that a 2016 paper's title describes a Red Pitaya readout for kinetic inductance detectors (E-01, I-4, reference triage). No Critical severity or Contradicted verdict rests on it.
