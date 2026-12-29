# Verification log

Done in a fresh context: yes
Web access: yes (arXiv and DOI records; zenodo.org is blocked by the network policy and was not tried again)

## 1. Sources

No source cited in the review ended as error or could not open.

Valid and supporting their use: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources; quotations matched against the downloaded arXiv text; three that the plain match missed because of two-column layout were read in the extracted lines).

Record only (cited in the reference triage, no finding rests on them): C-008 to C-014 (7 sources; records match, content not opened, status unverified).

Outside the citations table: a DOI for [49] held in a working file (10.1103/pwcr-y7ss) has no registry record. It was in no review file. The arXiv listing gives 10.1103/7pyw-tgjd, which matches; `01_checklist_and_references.md` and `04_references/ref_49.md` were updated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 table | exact accuracy, area / radius, at nth 0, 2.6, 10, 19 | 86.3/77.5, 70.6/64.7, 59.1/56.3, 55.4/53.7 | threshold on \|z\|, noise variance nth+1, noncentral chi-square | yes |
| D-03 | variance needed at nth 2.6 was 4.7–7.6 | 4.9–7.8 | inversion at 62% | no, changed to "about 5–8" |
| D-04, D-06, D-07 | margin 14–17; s 3.9/5.1 and 4.5/5.5 | same | best point minus exact; inversion | yes; radius case now set aside (Fig. 14a) |
| D-06 | s about 3.3 at nth 54 | 3.34 | inversion | yes |
| Fig. 14a sampling (new) | area-uniform | orange coverage 0.36, 0.34, 0.38 in three annuli; radius-uniform would give about 3 times more inside | pixel count, lower half | yes |
| A-02 | characteristic function / Hahn echo 0.6–0.75 at 15–20 dB | about 210/345, 120/188, 90/140, 53/73 | Fig. 7d at 900 dpi | yes |
| B-03 | 135, and about 83 | 135, 82 | 0.78 / (2/345.5); 0.78 / (2/210.5) | yes |
| C-03 | 130–300; about 110 | 128–294; 109 | F / (1/(73.6·74.6)); 200 × (54·55)/(73.6·74.6) | yes |
| B-04 | 20.8 dB; about 19 dB | 20.8 (300), 19.3 (210) | 10 log10(F(nth+1/2)/2), F = 0.8 | yes |
| A-03 | 300 K needs nth about 1030; 1400 is about 408 K | 1029; 408 K | hf/k = 0.2914 K | yes |
| A-04 | shot noise 0.022 | 0.022 | sqrt(0.25/512) | yes |

## 3. Quotations

All 29 claim texts were matched exactly against the paper's text by `build_claims.py`. The short quotation "generally agree well" is on p. 20 as stated. Figure readings behind Major findings were re-read at higher resolution (Figs. 3d, 4c, 7d, 13b, 14a); Fig. 10 was added.

## 4. Consistency

`claims.json` was built from the registry and blocks. After the changes below, `build_claims.py` reports no problem.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | App. C limits the characteristic-function fidelity at high nth and picks Hahn echo for robustness to drifts | no | added to the block and synthesis; verdict and Major kept, since no number is given and pi-pulse fits at 14–18 dB also lie above | — |
| A-03 | error bars were propagated from three methods | yes | none | — |
| B-03 | the data give 135 as stated | yes | none | — |
| C-03 | 200 lies inside the data | yes | none | — |
| D-03 | the sentence says only "for sufficiently large nth", and chance is reached then | partly | verdict lowered to Partially Supported; severity Major kept, the baseline must still be changed | p. 9 sentence with Eq. (D6), p. 22: accuracy does tend to 50%, so that half of the claim holds; "rapidly", as plotted, does not |
| D-04, D-07 | the dataset could differ from the reconstruction | yes after adding Fig. 14a density and the 90.4% anchor | answered with evidence; verdicts kept | — |
| D-06 | radius-uniform class B gives 5.1 | no | answered with evidence (Fig. 14a is area-uniform); verdict and Major kept, a factor of about 4 survives | — |
| E-01 | "up to" refers to the best of the protocols | no | added to the block; confidence High to Medium; verdict and Major kept | — |
| E-03 | the comparison is a side statement; the classifier may use small n | partly | severity lowered Major to Minor | abstract (p. 1) and Sec. VI (p. 10) make no SU(1,1) comparison; their baselines are homodyne, number-resolving and heterodyne detection, so every conclusion stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 Contradicted, although the sentence's limit statement is true | Partially Supported | group_D, synthesis, claims.json | D-03 | yes |
| 2 | E-03 rated Major | Minor; moved from main problems (I-4) to minor points | group_E, synthesis | E-03 | severity |
| 3 | B-04 Supported while the same calibration doubt made C-04 Partially Supported; "above 20 dB" is about 19 dB on the lower scale | Partially Supported, Minor, blocked by A-02 | group_B, synthesis | B-04 | yes |
| 4 | Class-B sampling treated as open, although Fig. 14a shows it | area-uniform figures lead: margin about 14 points, factors about 4 and 4.5 | group_D, group_E, synthesis, methods | D-04, D-06, D-07, E-02 | no |
| 5 | Recomputation does not reach the paper's 90.4% near nth = 0; effect not stated | stated, with its direction (factors would shrink) | group_D, synthesis | D-03 to D-07 | no |
| 6 | A-02 said the calibrations agree "below about 35 dB"; it is above | corrected; App. C's own explanation added | group_A, synthesis, methods | A-02 | no |
| 7 | E-01 confidence High on a judgement of wording | Medium | group_E, synthesis | E-01 | no |
| 8 | [30] cited as a source in a block without having been opened | sentence removed; triage-only sources listed as unverified | group_E, citations.json | E-03 | no |
| 9 | D-03 did not use Fig. 10 | added: its SU(1,1) lines show the same fast fall | group_D, group_E | D-03, E-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 to C-014, on which only the record checks in the reference triage rest. No verdict or severity depends on them.
