# Verification log

Done in a fresh context: no. This run had no sub-agent tool, so the whole method, including this phase, ran in one agent, as SKILL.md allows. The checks below were done by re-reading the phase files against the paper and the downloaded sources, with scripts where possible, but the checker had seen the reasoning behind the review.
Web access: yes

Run history: the run was interrupted once. A coordinator message reported that a usage limit had cut the session off and that it had reset. At that point the output folder held `run.json`, `prompt.md` and `00_extraction.md`. The last of these was checked for completeness: all ten sections were present and it ended with the Summary. The run resumed at Phase 1, and no phase was redone.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Beenakker & van Houten, PRL 66, 3056 (1991) | metadata | could not open | — | kept as unverified; no verdict rests on it; Eq. (1) checked in C-001 |
| C-006 | Golubov et al., RMP 76, 411 (2004) | metadata | could not open | — | kept as unverified; named only as a checklist benchmark |
| C-007 | Octavio et al., PRB 27, 6739 (1983) | metadata | could not open | — | kept as unverified; B-01 rests on the paper's figures and C-002 |

Valid: C-001, C-002, C-003, C-005, C-008, C-009 (6 sources). All 9 records were confirmed with `scripts/verify_citations.py citations.json` (9 matches). Each quotation was matched against the downloaded text of its source by script: 5 matched exactly, and C-002 matched apart from a page number that interrupts the sentence in the PDF text. The APS and ACS publisher pages returned HTTP 403, so the arXiv versions were read; this is recorded in each note.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | eΔ/ħ ≈ 18.5 nA (Δ = 76 µeV) | 18.50 nA | (1.602e-19 C)(76e-6 × 1.602e-19 J)/1.0546e-34 J s | yes |
| D-01 | 13.4 nA for Δ = 55 µeV | 13.39 nA | same with 55 µeV | yes |
| D-02 | 0.553 at τ = 0.8 | 0.5528 | max over φ of τ sin φ /(2 sqrt(1 − τ sin²(φ/2))) = 1 − sqrt(1 − τ) | yes |
| D-02, M3 | expected step ≈10 nA | 10.2 nA | 0.553 × 18.5 | yes |
| B-02 | Δ*_0/k_BT_c = 1.60 | 1.60 | 76 / (86.17 × 0.55) | yes |
| B-02 | 77, 75, 72 µeV from n = 1, 2, 3 | 77.5, 75, 72 | Δ = n eV/2 with V = 155, 75, 48 µV | yes |
| A-06 | 27 % above T_c | 27 % | 700/550 − 1 | yes |
| C-01 | asymmetry ≈100–150 | 100–157 | 1.5 µA/15 nA; 2.35 µA/15 nA | yes |
| C-01 | 0.05 rad per nH | 0.046 rad | 2π (1 nH)(15 nA)/2.068e-15 Wb | yes |
| C-09 | ≈2.5 nA per point with 16 ramps | 2.5 nA | 10 nA/sqrt(16) | yes |
| C-09 | ≈30 % smaller gap | 28 % | 1 − 55/76 | yes |
| C-11 | ξ ≈ 0.9 µm | 0.87 µm | ħ(1e5 m/s)/(76 µeV) | yes |
| D-03 | E_A,min ≈ 34 µeV; thermal factor ≈1 within 10⁻³ | 34.0 µeV; 0.9993 at 50 mK | 76 sqrt(0.2); tanh(34/(2 × 4.31)) | yes |
| D-04 | −60 %, −44 %, −25 % | 60.5, 44.2, 25.4 % | (3.8−1.5)/3.8 etc. | yes |
| B-05 | factors 1.8 and 2.7 | 1.83, 2.73 | 55/30; 82/30 | yes |
| E-04, E-06 | hf/e ≈ 9.3 µV; hf/2e ≈ 4.65, 6.2 µV; hf(11.5 GHz) ≈ 48 µeV | 9.31; 4.65, 6.20; 47.6 | h f/e | yes |
| F-05 | ≈27 % of eΔ/ħ | 27 % | 5/18.5 | yes |
| Synthesis counts | 22 S, 24 PS, 3 U, 2 C, 0 CE (51) | same | counted from claims.json | yes |

## 3. Quotations

All 51 claim texts were compared with the paper by script, after normalizing punctuation and spacing, against two text extractions (pdftotext with and without layout). 45 matched in full. The remaining 6 (B-02, C-05, D-02, D-03, E-01, F-02) failed only where a column or page break, or stray equation glyphs, interrupt the extracted text. Every word trigram matched except those spanning a break, and the six were confirmed by reading the rendered pages. No claim text exceeds 60 words. Locations were checked against the rendered pages.

## 4. Consistency

Verdict, severity and confidence were compared by script between the scrutiny blocks, Appendix A of the synthesis and `claims.json`; no differences. One inconsistency was found and fixed: the Group C summary line gave 4 Supported / 8 Partially Supported, but the blocks contain 5 / 7.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-06 (M1) | The scale factor is gate-independent, so it cannot manufacture steps, and the CPR shape independently shows high τ for each mode. | yes: the steps come from the data, but with a fixed scale and equal τ the mode count follows from amplitude; equal-τ modes give the same CPR shape as one mode, so shape alone cannot count them (sentence added to C-06) | answered with evidence |
| C-09, C-10 (M2) | The paper calls them "effective" transmissions and says they are lower bounds and model-dependent. | yes: the abstract says "demonstrate strong gate tunability" without that qualifier; the verdict already reflects the narrower, model-dependent form | none |
| F-05 (M3) | The deficit is openly discussed and attributed to switching dynamics, which no available model can quantify. | yes: acknowledged in D-06 (Supported); the narrower form of F-05 stands; finite length and Δ(V_G) are not considered by the paper | none |
| E-04 (M4) | [76] links such MAR modulations to a modified Tien–Gordon equation, and the features reappear at 3 GHz. | yes: S5 reports only a shift in power, not a sideband-spacing test; a classical ac modulation gives similar fans | none |
| E-11 (M5) | The results section says only "suggests"; theory [48] predicts non-adiabatic effects at 11.5 GHz. | yes: E-10 (Minor) reflects the hedged version; E-11 judges the stronger introduction wording | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Group C summary counts wrong (4 S / 8 PS) | set to 5 S / 7 PS | 03_scrutiny/group_C.md | none | no |
| 2 | D-08 listed D-06 under blocked-by, but D-06 is Supported | blocked-by removed | 03_scrutiny/group_D.md | D-08 | no |
| 3 | E-02 had an empty "Blocked by: none" line | removed | 03_scrutiny/group_E.md | E-02 | no |
| 4 | C-06 did not state why the CPR shape cannot count modes | sentence added from the defence pass | 03_scrutiny/group_C.md | C-06 | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: no source was marked as an error, so no search for an erroneous source was needed; the unverified sources C-004, C-006 and C-007 are not the basis of any verdict (checked: they do not appear in any Basis line).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (Beenakker & van Houten 1991; the review relies on its Eq. (1) only through C-001), C-006 (Golubov et al. 2004; checklist benchmark for AH-1, AH-2), C-007 (Octavio et al. 1983; checklist benchmark for AH-5, mentioned in B-01 as not opened). No verdict rests on them.
