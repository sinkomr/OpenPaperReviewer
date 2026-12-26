# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Hedrick et al. 2026, arXiv:2603.13183 | full_text | error | unsupported | patched in place: the RRR of 32 +/- 19 is for e-beam evaporated films, not sputtered ones (A-02 literature line). Its other uses (roughness against grain size) hold. |

Valid: C-001, C-002, C-003, C-005, C-006, C-007 (6 sources). Records of all 7 matched by `verify_citations.py`. Quotations of C-001 to C-005 were found in the downloaded texts; those of C-006 and C-007 were found in the OpenAlex abstracts, fetched again here.

## 2. Numbers

Figs. 7 and 8 were digitized again from the embedded images with a separate script (axis positions from gridlines, one height per bin).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-4: Fig. 7 entries | 6496, 4815 | 6462, 4797 | sum of bin counts | yes, within 1% |
| C-03, I-4: Fig. 7 medians (1e-8 a.u.) | 3.06, 0.02 | 3.056, 0.017 | binned median | yes |
| C-03: cuts that give the quoted medians | AJA near 3.1, over half removed; SEGI near 1, about 84% removed | AJA 3.11, 54%; SEGI 0.92, 84% | scan of amplitude cuts | yes |
| C-04, I-4: ratio at cuts 0.1, 0.5, 1.0 | 2.35, 2.10, 1.93 | 2.35, 2.10, 1.93 | ratio of medians | yes |
| C-02, I-4: Fig. 8 records | 6748, 6747 | 6719, 6715 | sum of bin counts | yes, within 0.5% |
| C-02: records below 0.2e5 | about 3/4 SEGI, 1/10 AJA | 0.76, 0.10 | fraction | yes |
| C-01: time to 1/3 peak, area 0-8 ms | 1.6 and 1.1 ms, ratio 1.45 | 1.64 and 1.09 ms; 1.86/1.28 = 1.45 | rerun of the Fig. 6 script, checked by eye on the image | yes |
| I-3, D-02: bias ratio and amplitude estimate | 1.99, 1.37 | 1.99, 1.37 | 32/16.1; 1.99/1.45 | yes |
| I-2, D-05: time-constant ratio | 2.08 | 2.08 | (37/29)^3 | yes |
| B-05: current ratio | 3.47, 1.86 | 3.47, 1.86 | (37^5-15^5)/(29^5-15^5), square root | yes |
| B-02: uncertainty of the Tc difference | about 7 mK | 7.1 mK | 5 x sqrt(2) | yes |
| New, D-02: AJA/SEGI percentiles | — | amplitudes 1.6-2.1; integrals 1.5-2.3 | median, 95th, 99th percentiles above cuts 0.5e-8 (Fig. 7) and 0.3e5 (Fig. 8) | added |
| New, D-05: transit time and sensor scale | — | about 18 us; about 1.4 ms | (0.02 cm)^2 / 22.5 cm2/s; 100 us x (80/33)^3 | added, marked rough |

## 3. Quotations

All 32 claim texts were matched against the paper: 30 exactly. B-03 (degree sign and subscript) and C-06 (line-break hyphen) were not matched by the program and are verbatim on reading. Short quotations in the Critical and Major blocks were checked against the text. The Fig. 5 labels (A-08) were checked on the page image.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; verdicts, severities and confidences in the synthesis table were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The claim is about fabrication parameters; heating and air transfer are part of the Al deposition | no | verdict raised to Supported (was Partially Supported, Major) | Table 2 and Sec. 2.2: the listed differences are all of the Al deposition. The sensor differences bear on D-01 and D-02, where they remain |
| A-02 | SEGI is the baseline used before (Sec. 1) | partly | none: a headline claim standing only in narrower form is Major by rule | — |
| A-03, A-07, I-5 | Fig. 4 shows much larger features | yes, A-03 | none | — |
| A-04 | The correlation is background on film selection; no conclusion rests on it | no | severity lowered Major to Minor | Secs. 3.1-3.2 and 9 report the two films' values directly; the Sec. 1 correlation is not used again |
| B-04 | Both channels were biased by the same procedure | partly: same procedure does not fix the resistance fraction | none | — |
| C-02 | The upper edges differ whatever the trigger, and Sec. 7 limits the result to uncalibrated response | partly | none: coincidence-only SEGI records cannot be excluded, so the claim holds in narrower form | — |
| C-03, C-04, I-4 | Sec. 7 says the distributions are "selected" | yes: the rule is not given | none; range of cuts now stated in I-4 | — |
| D-01 | Sec. 7 limits the result to uncalibrated response | yes: the abstract does not carry the limit | none | — |
| D-02 | Fig. 8 integrals differ by more than the bias gives | no | answered with evidence (ratios 1.5-2.3 against 1.99); saturation caveat added | — |
| D-03 | Sec. 8 already says neither mechanism is established | partly | severity lowered Major to Minor | Sec. 8 ("does not establish either mechanism") and Sec. 6.1 (TES response as a cause); correcting the caption leaves those conclusions standing |
| D-04, E-02 | Sec. 8 hedges and lists the measurements as future work | yes: Secs. 6.2 and 9 go on as if measured | none | — |
| D-05 | TES time constants are far below 1 ms, so the tail must come from quasiparticles | no | answered with evidence (scaling from C-007; transit estimate with C-006) | — |
| E-01 | Area goes as the square if diffusivity improves with lifetime | yes, E-01 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 films called sputtered | now e-beam evaporated; C-004 status corrected | group_A.md, citations.json, synthesis | A-02 | no |
| 2 | A-01 judged a statement about matched detectors that the claim does not make | Supported, Medium | group_A.md, synthesis, 05_methods.md, claims.json | A-01 | yes |
| 3 | A-04 severity | Minor; moved to minor points | group_A.md, synthesis | A-04 | severity only |
| 4 | D-03 severity | Minor; moved to minor points | group_D.md, synthesis | D-03 | severity only |
| 5 | Bias estimate not compared with Figs. 7-8; saturation not discussed | added | group_D.md, synthesis | D-02 | no |
| 6 | Obvious reply on sensor speed unanswered | added rough estimates | group_D.md, synthesis, citations.json, ref_1.md, ref_6.md | D-05 | no |
| 7 | Range of cuts for the 1.9-2.4 ratio not stated in the synthesis | stated | synthesis | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the C-004 attribution to sputtered films.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. C-006 and C-007 were read as abstracts only; C-001, C-002, C-003 and C-005 as preprints. Not verifiable from the paper: the selection behind the quoted medians, the trigger channel, and the sensors' operating points and time constants.
