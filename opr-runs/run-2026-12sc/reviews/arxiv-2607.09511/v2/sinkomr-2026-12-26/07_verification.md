# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Tsintzis et al. 2024 | full text (arXiv) | error | unsupported | cited for an inverse-detuning law (B-03) and a cos(φ/2) dependence (B-07) that were not found in it; those two uses dropped, the other uses stand |
| C-004 | van Loo et al. 2026 | full text (arXiv) | error | other | recorded quotation was not verbatim; replaced with the source's sentence, which supports the same statement |

Valid: C-001, C-003, C-005, C-006 (4 sources).

Records: `verify_citations.py` matched C-001 to C-005; C-006 has no DOI or arXiv identifier in the table and was confirmed from the Zenodo record (title, licence CC BY 4.0, file list, README). Quotations of C-001, C-002, C-003 and C-005 matched the source text mechanically; C-006's is in the record's description.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2 | 4.3 ± 0.6 MHz, 3.7 % | 4.3 ± 0.64, 3.7 % | 117.7 − 113.4; √(0.5² + 0.4²); 4.3/117.7 | yes |
| C-02 | 24 of 28 positive, mean +0.026 | same | `refit.py` rerun; extremes agree with Fig. 3b | yes |
| C-02 | ε14/ε23 ≈ 0.026; x ≈ 0.33 | same | Eq. (22); √(1.054² − 1) = 0.33 | yes |
| D-05 | ±12 µeV; µ/2t = 0.3 | same | ±0.4 mV × 0.03 eV/V (up to 13.5 µeV, scan slightly off centre); 12/40 | yes |
| E-01 widths | band-metric widths and model widths in `figs.py` | same as `vis.py ... band` | 0.28, 0.16, 0.32, 0.43, 0.12, 0.08, 0.24, 0.14 mV; model 18.3, 18.3, 17.7, 17.4, 6.3, 6.3, 11.4, 12.6 µeV, rounded | yes |
| E-01 ratios | about 25–75 % | 27–76 % (band); about 30 % to 150 % (rms, two lower limits) | width × 30 µeV/mV ÷ model | yes for one metric only; corrected |
| E-03 | about 3 periods | 2.8 | 0.1067 GHz × 26 ns | yes |
| B-03 | 1.84 GHz, 549 MHz; errors ×√89 | same | 156.6/0.085; 156.6/0.285; √89 = 9.4 | yes |
| B-06 | 5.2 mT | 5.17 mT | (h/2e)/0.4 µm² | yes |
| B-01 | 0.44 and 0.43 µeV | same | 4.136 × 0.107; 7.5²/130 | yes |
| C-08 | factor of two | confirmed | Eqs. (9), (10): splitting 2(ε23 ± ε14); Eqs. (23), (24) consistent with f = 2ε/h | yes |

## 3. Quotations

All claim texts were matched against the paper's text by `build_claims.py`: 28 exact, 4 as words only (B-05, B-06, C-06, C-08), 2 not found (C-07, E-01). The two not found are split by a line-break hyphen or page number and were checked by hand: verbatim. B-05, B-06, C-06 and C-08 differ only in symbols, numbers or layout in the extraction. The passages behind the Major findings (abstract, p. 6, Fig. 3 caption, p. 9, Methods V, VII, VIII, XI) were read in the paper's text.

## 4. Consistency

No disagreement found before the changes below; `claims.json` is built from the registry and blocks, and `validate_review.py` was run afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The body already says the frequencies agree to about 5 % and the Fig. 3 caption says "nearly equal"; a 4 % difference is within run-to-run spread | partly | kept Major (the abstract and conclusion drop the qualifier on a headline claim); confidence High → Medium; heading no longer asserts a real difference; separate sweeps and calibration added | — |
| D-05 | A closing remark, outside abstract and conclusion, "under the same measurement conditions"; the lever arm and t are model values, and with a much smaller t the scan could reach decoupled dots | partly | severity lowered Major → Minor; verdict unchanged (under the paper's own values the scan does not reach decoupled dots) | Abstract (p. 1) and Conclusion (p. 9) do not use the comparison; their detuning statements rest on the hybrid-gate selection rules (Fig. 3c–j) and single-dot and same-chain detuning (Fig. 4a–f), so every conclusion stands if the sentence on p. 9 is withdrawn |
| E-01 | "Close agreement" means the trends in ED10/ED11; Methods VII says no fit was made; noise was tuned on ED7/ED8, not Fig. 4; widths depend on metric and on lever arms that may differ between dots | partly | kept Major (the abstract's "close agreement" goes beyond the Methods' "qualitatively"); supporting numbers qualified for metric and lever arm | — |
| E-03 | Rabi oscillations with single-shot readout are how the paper defines its demonstration (conclusion, p. 9); Eq. (1) gives a longitudinal term for a second axis, visible as a tilt in Fig. 3i,j | yes, in E-03 | none: a tilt under static detuning is not demonstrated two-axis control and no idle coherence is measured; whether "qubit" requires them is a judgement, kept at confidence Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 cited for statements it does not contain | citations removed; reasoning rests on the paper's Eq. (1) and perturbation theory | group_B, citations.json, synthesis | B-03, B-07 | no |
| 2 | C-004 quotation not verbatim | replaced | ref_27, citations.json, synthesis | A-01 | no |
| 3 | D-05 rated Major | Minor; moved to Section 4 of the synthesis | group_D, synthesis | D-05 | no (severity only) |
| 4 | C-02 stated as a real difference; sweeps treated as if points were independent | "equality not shown"; separate sweeps noted; confidence Medium | group_C, synthesis | C-02 | no |
| 5 | E-01 widths given without their metric dependence; inner/outer ratio called independent of lever arm, although dots can differ; "no T2" wording ignored ED10i | qualified | group_E, synthesis | E-01 | no |
| 6 | E-04 basis cited C-005, which says nothing about priority | basis now C-002, C-003 | group_E, citations.json | E-04 | no |

The figures were checked against the scripts and Fig. 3b and are unchanged.

Final sweep: the two sources with errors remain in use only for statements they support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Cited works were read as arXiv versions.
