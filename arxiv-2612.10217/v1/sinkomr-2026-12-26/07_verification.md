# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's output files, not the reasoning that produced them)
Web access: yes

## 1. Sources

No source ended as an error or could not be opened among those a finding rests on.

Valid: C-001 to C-007 (7 sources). C-007 was recorded as unverified before this phase; its preprint (arXiv:2503.12889) was opened here.

Records only, unverified: C-008 to C-011. They appear in the reference assessment table (`01_checklist_and_references.md`) and had no entry in the citations table; added here. No finding rests on them.

All 11 records match (`verify_citations.py`).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-2 | 1.23×10^-5 (B 0.25); 2.0 (B 0.5); 2.2 (m ≤ 6000, B 0.54) | 1.23; 2.04; 2.22×10^-5 | refit of the digitized points, r = (1−p)/2/(53/24); points compared with Fig. 4a by eye | yes; "1–2×10^-5" corrected to 1.2–2.2 |
| E-01 (added) | sensitivity to weighting | 1.33 (B free); 2.04 (B 0.5); 2.20×10^-5 (m ≤ 6000) | weights 1/0.0015 below m = 300, 1/0.004 above | added |
| E-02 | 1.9×10^-5 | 1.93×10^-5 | 1 − 0.9999807 | yes |
| E-04 | 4.8; at most 4.2 | 4.82; 4.16 | 7.42/1.54; 6.4/1.54 | yes |
| E-08 | 0.61 and 0.82×10^-5 | 0.607; 0.816×10^-5 | 1.54×(1−0.443−0.163); 48 ns/(3×1.96 ms) | yes |
| E-08 (added) | T1 needed for 0.61×10^-5 with T2 = 2T1 | 2.6–2.7 ms | 48 ns/(3×0.607×10^-5) | added |
| E-10 | 8.4 and 8.0×10^-6 | same | read from Fig. 4b, log axis | yes |
| C-01 | 7×10^2; 2.6×10^3 s^-1 | 735; 2604 s^-1 | median of 1/T2E − 1/(2T1), Table 1 | yes |
| C-01 (added) | Ref. [14] UHV: 5×10^2 without drive lines, 3.9×10^3 with | 496; 3898 s^-1 | same, its Tables 1 and 2, 11 qubits each | added |
| C-03 | 1.20 / 0.47 ms echo | 1.20 / 0.47; Ramsey 0.43 / 0.26 ms | Table 1, Q1–Q7 against Q8–Q12 | yes |
| C-06, C-07 | 0.358, 0.897; 0.17, 0.30 ms | same | Tables 1 and 7 | yes |
| C-08 | six of twelve | six | ratios from Table 1 | yes |
| B-02 | 1.6–1.7 | 1.64 | 1.6/0.974 | yes |
| E-05 | 7.6×10^-5; T2 0.45 ms | 7.6×10^-5; 0.45 ms | Eq. (30), Table 1 | yes |
| Topic 4 | 8×10^-6, 4×10^-6, 8×10^-5 | 8.3×10^-6, 4.2×10^-6, 7.8×10^-5 | 4/(3π^2) (2π δf t)^2 | yes (the dispersion for Q1 is from recall, not checked) |

## 3. Quotations

All 52 claim texts were matched mechanically against the paper's text: 52 exact. The other quotations checked by hand (abstract sentences, p. 2, p. 3, p. 34, p. 35, captions of Figs. 2–4) agree. Source quotations in `citations.json` were matched by eye against the downloaded texts; equation symbols in C-005 lose their sub- and superscripts in plain text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the corrections, and `validate_review.py` reports no mismatch with the synthesis table. One attempt to lower C-03 to Minor was rejected by the validator (a partly supported headline claim is Major) and was reverted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Long Ramsey and echo times show low noise; echo times exceed earlier ones | partly; the echo proxy was reported one-sidedly | verdict and severity kept; proxy rewritten | — (no before-and-after noise measurement anywhere) |
| C-05 | Ramsey decay is sensitive to slow noise, so long T2R means little of it | yes | none | — ("reduced" still needs a baseline) |
| C-03 | No net penalty across devices; the added noise is refocused, and the abstract says so | no | block and I-3 rewritten with the population means; severity kept | The abstract states the refocusing, which narrows but does not remove "any penalty"; the rubric makes a partly supported headline claim Major |
| E-01 | A p^m + B with free B is standard and fits all points; B absorbs preparation, measurement and leakage | partly | added to I-2 and E-01; kept Major | — (B is not reported and the data do not fix it) |
| E-02 | Both quoted values are below 1.9×10^-5 | yes | none (summary wording corrected) | — |
| E-03 | It averages 3–6 runs and is not the headline number | yes | none | — |
| D-07 | The prediction (379 µs) equals the threshold input (380 µs), so a self-consistent threshold gives the same result; the method is stated | no | severity Major → Minor | p. 34 states the grouping rule; pp. 3 and 35 give 379 against 380 µs. No conclusion in the abstract rests on the independence |
| E-08 | T1 fluctuates up to 4.30 ms; the total lies in the plotted band | no | severity Major → Minor | Table 1 (T1 max) and Fig. 4b caption (percentile band); the outlook on p. 4 rests on short-gate leakage, not on the 48 ns split |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Echo comparison with Ref. [14] used only its devices without drive lines and said the data "point the other way"; its drive-line set dephases faster than the qubits here, and echo does not probe slow noise | Proxy described as mixed | group_C, synthesis, ref_14 | C-01 | no |
| 2 | Population means that favour the paper were missing | Added Ramsey and echo means | group_C, synthesis | C-03 | no |
| 3 | B-05 rated Contradicted; the narrower statement holds | Partially Supported | group_B, synthesis | B-05 | yes |
| 4 | E-10 rated Contradicted; 7.3×10^-6 lies inside the plotted coherence band | Partially Supported | group_E, synthesis | E-10 | yes |
| 5 | D-07 and E-08 severity | Major → Minor; moved to the minor points | group_D, group_E, synthesis | D-07, E-08 | no |
| 6 | Range "1–2×10^-5" and "about 2×10^-5" left out B = 1/3 and 2.2 | 1.2–2.2 / 1.4–2.2×10^-5; weighted refit added | group_E, synthesis, methods | E-01, E-02 | no |
| 7 | Ref. [19] was unread; it removes hydrogen at 500 °C and tests no 250 °C anneal | Source opened; block, synthesis and citation updated | group_A, synthesis, citations | A-09 | no |
| 8 | Four assessed references had no citation entry | Added as unverified | citations, synthesis | none | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the withdrawn statements in corrections 1, 3, 4 and 6.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 to C-011 (records only). No verdict or finding rests on them. The transmon dispersion formula behind the Topic 4 estimate is from recall. The search for lower published gate errors was not repeated in this phase.
