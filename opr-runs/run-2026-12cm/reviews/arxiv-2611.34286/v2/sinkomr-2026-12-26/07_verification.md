# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network settings, among them hal.science)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Drużbicki et al. 2013 ([21]) | metadata | could not open | — | stays unverified; only E-04 (Cannot Evaluate) touches it |
| C-012 | Rudzki et al. 2017 ([9]) | metadata | could not open (record only, content not read) | — | used only for the journal name, which the record lookup confirms |

Valid: C-001 to C-010 (10 sources).

Record lookup (`verify_citations.py`): 12 of 12 match. Recorded quotations found in the OpenAlex abstracts for C-001, C-002, C-003, C-006, C-007, C-008 and C-009; the C-010 quotation differs only in the abstract's symbol markup. C-004 and C-005 were checked in the preprint texts Phase 4 read. The author list behind the remark on [30] was confirmed at Crossref.

C-006 carries a Contradicted verdict (B-07). OpenAlex lists a HAL copy that Phase 4 had recorded as not existing; it could not be opened here (host refused). The note was corrected. The verdict rests on the paper's own Figs. 3 and 4 and does not depend on the full text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, m = 2 PH line slope | 19.8 decades per K⁻¹ | 19.8 | 379 / (2.303 × 8.314e-3) = 19 795 K | yes |
| D-02, m = 4 PH line slope | 13 | 13.0 | 249 / 0.019145 = 13 006 K | yes |
| D-02, m = 2 line reaches 100 s | 1000/T ≈ 3.67 (272 K) | 3.68 | line in Fig. 3a ends at (3.54, 0.2 s); 3.54 + 2.7/19.8 | yes |
| D-02, m = 2 line at 3.72 K⁻¹ | near 1000 s | about 700 s | 2 + 19.8 × 0.043 = 2.85 | no; corrected |
| D-02, gap factors | about 25 to 1000 | about 20 to 600 | m = 4: 17 s / 0.8 s; m = 2: 80-700 s / 0.6-1.2 s | no; corrected |
| D-02, m = 4 line at 3.75 K⁻¹ | about 17 s | about 17 s | 2 − 13 × 0.057 = 1.26 | yes |
| D-02, m = 3, 5-7 extrapolation length | 1.3-2.5 decades | 1.3-2.5 | log10(100 / last measured τ) | yes |
| D-05, I-1, cooling Tg for m = 6, 7 | 9-13 K from both processes | m = 6: 10 K (PH), 22 K (α); m = 7: 9-10 K (α), 13 K (PH) | Fig. 7 and Table S3 | no; corrected |
| E-01, points off the fits | 3 (m = 2), 1 (m = 3) | same; m = 2 values about 225, 275, 475 | Fig. 8 rendered | yes |
| E-03, rearrangement of Eq. 6 | identity | identity | ln ln r = c [ln(T0 − T) − ln A] | yes |
| C-04, m_f for m = 2 | 23.6 | 23.6 | 83 / (2.303 × 8.314e-3 × 184) | yes |
| C-04, span of α data | 1.6 decades | 1.8 | log10(4e-6 / 7e-8) | no; corrected |
| B-05, σ from Fig. S16a | 6.7e-8 S/m | 6.7e-8 | 1.2e4 × 2π × 0.1 = 7.5e3 s⁻¹; × 8.854e-12 | yes |
| B-06, ratios of activation energies | 1.09-1.12 | 1.09-1.12 | six ratios from Table S2 | yes |
| A-02, SmC* widths | 12.4, 4.5, 16.3, 5.2, 15.2, 3.8 K | same | Table S1 differences | yes |

Figure readings checked on the rendered figures: Fig. 3a-c (PH points and lines), Fig. 7, Fig. 8, Figs. 2 and S2b (m = 3 heating value about 307 K against 289.5 K in Table S1, A-07), Fig. S16a, Fig. 4.

## 3. Quotations

`build_claims.py` against the paper text: 33 of 35 claim texts exact; B-06 and B-09 matched as words only (symbols) and were compared by hand with Sec. 3.2: both verbatim. None unmatched. Other paper quotations behind Major and Contradicted findings ("in all mixtures", the Table S1 cell, the formulas in B-05 and B-07) were compared with the text: verbatim.

## 4. Consistency

`claims.json` is built from the registry and blocks. Verdicts, severities and confidences agreed between blocks, synthesis Appendix A and `claims.json`; rebuilt after the E-03 change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Low-temperature PH points are affected by cold crystallization on heating (Sec. 3.3), and the m = 2 line visibly stops short of them; the same method worked in a related mixture | partly | answered with evidence; severity stays Major | — |
| D-05 | The abstract says only "suggesting" and "may"; the heating steps for m = 5-7 match well | yes, for the heating steps | none; stays Major because the PH half depends on the same extrapolations | — |
| E-01 | The relationship is only "proposed", and departures reflect partial crystallization (Secs. 3.2, 3.3) | partly | answered with evidence; stays Major, since no exclusion is stated and Sec. 5 says all mixtures | — |
| E-03 | The sentence is hedged ("possible coupling"), and similar c values show a common form | no | severity lowered Major → Minor; verdict unchanged | Abstract and Sec. 5 do not assert coupling: they claim an empirical relationship of common form (Sec. 5, first and last sentences), which rests on Fig. 8 and Table S4, not on Fig. 9, and so survives |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | m = 2 line value and the range of gap factors overstated | about 700 s; factors of 20 to 600 | group_D, 06_synthesis | D-02 | no |
| 2 | Cooling Tg for m = 6 said to be 9-13 K from both processes; it is about 22 K from α | stated per mixture | group_D, 06_synthesis | D-05 | no |
| 3 | Review asked for uncertainties on extrapolated temperatures without noting the error bars in Fig. 7; did not note that the m = 2 line stops at 283 K, the Fig. 7 gap for m = 2, the Sec. 3.3 remark on crystallization, or the precedent in [19] | added | group_D, 06_synthesis, 00_extraction, ref_19 | D-02 | no |
| 4 | Upper heating step not mentioned among the good correspondences | added | 06_synthesis | D-05 | no |
| 5 | The paper's likely explanation for the excluded ratio points not addressed | added | group_E, 06_synthesis | E-01 | no |
| 6 | E-03 rated Major although no conclusion asserts the coupling | Minor; issue I-3 moved to section 4; summary now names two points | group_E, 06_synthesis | E-03 | severity only |
| 7 | α data span for m = 2 given as 1.6 decades | 1.8 | group_C | C-04 | no |
| 8 | [35] recorded as having no open copy | HAL copy recorded, with the refusal | citations.json, ref_35, 06_synthesis | B-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [21] (C-011), the literature fit for MHPSBO10 and the use of [21] under E-04 (Cannot Evaluate); [9] (C-012), only the journal name in section 4 of the synthesis. No Contradicted verdict or Critical finding rests on either.
