# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Sato, Aman and Hirai (1988), Ref. 49 | metadata | could not open | n/a | stays unverified; A-06 stays Cannot Evaluate |
| C-011 | Eto et al. (2001), Ref. 51 | metadata | could not open | n/a | stays unverified; A-04 keeps its caveat |
| C-013 | Lobad, Averitt and Taylor (2001), Ref. S7 | metadata | could not open | n/a | stays unverified; no verdict rests on it |

Valid: C-001 to C-008, C-010, C-012 (10 sources). Quotations were matched mechanically against the downloaded texts; the C-005 quotation is interleaved with a figure in the extraction and was checked by eye. C-012 (Ref. 30), unread until now, was found as arXiv:2406.16831 and read.

The record lookup reports a year mismatch for C-002, C-003, C-005 and C-008. In each the lookup returns the year the arXiv copy was first posted and the reference gives the publication year; these are not errors.

The benchmark sources inside the core checklist cards belong to the method and are referred to by card id; they were not re-opened and have no entry. Works of the paper that the review mentions only to say they were not needed or not opened have no entry. One file in the work folder (cond-mat/0009242) is an unrelated paper downloaded while looking for Ref. S7; the review does not cite it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1 | r = 0.98 all; 0.74 for T ≤ 80 K; 0.94 above | 0.979; 0.71; 0.94 | Pearson r on 24 pairs re-read from Fig. 3a | yes, except 0.74 (changed to about 0.71) |
| A-04 | 3.89 and 3.65 km/s | 3.89; 3.65 | 20e9×790e-9/(2×2.1×cos15°); √(3×43.8e9×0.78/(6300×1.22)) | yes |
| C-06, I-3 | 0.39, 0.78 km/s; ratio 0.22 | 0.39, 0.78; 0.22 | 3.89×(2/20), 3.89×(4/20); 4/18 | yes |
| C-08, I-4 | ω² factors 2.8 and 4 | 2.78; 4 | (20/12)²; (4/2)² | yes |
| C-04 | 4.5; 0.73 | 4.5; 0.73 (18 GHz), 0.76 (12 GHz) | 2.74/0.61; 0.87/1.19; 0.90/1.19 | yes, but see correction 1 |
| C-02 | period 90-100 ps at 30-35 K, 10-11 GHz | 81-89 ps, 11-12 GHz | second minus first trough, Fig. 4c at 800 dpi | no; corrected |
| D-01 | peak 27 GHz at 61, 14 GHz at 232; period to 90 ps | 24-26 GHz, 10-20 GHz (highest 10); 35 to 60 ps | Fig. 5a,b re-read | no; corrected |
| A-03 | 6 nJ, 1.6 mW; 1-6 K | 6.3 nJ, 1.6 mW; 1.3-6.4 K | πr²F; P/(2√(2π)κσ) | yes |
| D-05 | transient 15 K and 21 K | 15.3 K, 21.2 K | T₁⁴ = 7⁴ + (21.23⁴ − 7⁴)F/232 | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text: 18 exact, 14 as words only, none unfound. Among the word-only matches, those of Major findings were checked by hand. E-01 joined a sentence of the abstract to the end of a sentence of §III with an ellipsis; it was replaced by the §III sentence in the registry and block (correction 4).

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` were compared after the corrections; `claims.json` is built from the registry and blocks. No differences remain.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Fig. S5 shows the third term changes nothing at 7 and 80 K and is needed at 90 and 294 K | no | verdict lowered: Partially Supported, Major → Supported | Fig. S5(a,b) against S5(c,d), and S5 text: the claim is about which order describes the data, and the overlays show it; missing R² is a note |
| B-01 | The claim concerns temperature-dependent data, and even the other series lies inside the ranges | no | verdict lowered: Partially Supported, Major → Supported | Abstract wording, Fig. 2 and Fig. S16 (0.7-0.9, 7.5-10, 115-135 ps): the ranges hold for both series |
| B-03 | τ2 already turns up below 80 K within one model | partly | verdict lowered: Partially Supported, Major → Supported | Fig. 2(b), 65-80 K (6.5 to 8 ps, two-exponential), and Fig. S5(b): the claimed upturn does not depend on the model switch |
| B-04 | p. 10 limits the constant ratio to 80-310 K and errors are large | yes | none; confidence lowered to Medium (the abstract drops the range) | — |
| A-05 | The claim is about two runs per temperature; both 294 K series fall in the quoted ranges | partly | severity lowered: Major → Minor | Figs. S3, S16 and 2: every stated range, D-02 and B-09 stand as written; a run-to-run uncertainty is the needed caveat. The sign conflict is carried by D-03 |
| B-06 | The sentence claims features and tracking, and both are in Fig. S11; the τ2 assignment is hedged | no | verdict lowered: Contradicted, Major → Partially Supported, Minor | Fig. S11(a-c); Abstract ("potentially involving spin–lattice energy transfer") and p. 8 (origins not uniquely identified): no conclusion rests on the low-temperature proxy |
| C-02 | The abstract says "towards TN", and the traces reach about 12 GHz at 30-35 K | partly | kept (p. 12 assigns 12 GHz to 50 K and uses it in the ratio); confidence lowered to Medium | — |
| C-03 | Low-frequency weight clearly grows | yes | none | — |
| C-06 | The ratio is free of n and density | yes: rests on the LFC being a mode | none | — |
| C-08 | The model is called phenomenological | yes: p. 15 still says it reveals the origin | none | — |
| D-03 | The sentence cites only the fluence series, where it is true | no | kept (the other series contradicts it for the same condition); confidence lowered to Medium | — |
| D-05 | p. 17 says heating may contribute | yes: §III still says "further demonstrates" | none | — |
| E-01 | "Consistent with" is hedged | yes: "significant" has no measure | none | — |
| E-02 | The pulse-extrema sum at 35-55 K is several times its value in the higher FM state | no | verdict kept (magnetoelastic origin not shown); block now states the point | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the paper's 0.75 intensity ratio is computed from the 18 GHz maximum and that the paper mixes 18 and 12 GHz. The 12 GHz point gives 0.76, so this was not established | Assertion removed; I-2 retitled and rewritten | group_C.md, 06_synthesis.md | C-02, C-04 | no |
| 2 | Oscillation periods at 30-35 K overstated | 80-90 ps, 11-12 GHz | group_C.md, 06_synthesis.md | C-02 | no |
| 3 | Fig. 5 frequencies and period misread ("about 90 ps" was a trough delay) | Re-read values | group_D.md, 00_extraction.md | D-01 | no |
| 4 | E-01 quotation spliced from two places | Replaced by the §III sentence | 02_claims_registry.md, group_E.md | E-01 | no |
| 5 | Verdicts and severities from the defence pass | As in section 5 | group_A.md, group_B.md, 06_synthesis.md | A-02, A-05, B-01, B-03, B-06 | yes |
| 6 | C-08 and B-04, B-03 listed as blocked although they fail, or stand, on their own evidence | Blocked-by removed; dependencies kept | group_B.md, group_C.md | B-03, B-04, C-08 | no |
| 7 | E-02 block quoted only the 7 K pulse-extrema value | Added the 35-50 K values; I-6 reworded | group_E.md, 06_synthesis.md | E-02 | no |
| 8 | C-08 said the model drops the linear term without noting that it expands about a minimum | Reworded | group_C.md | C-08 | no |
| 9 | Ref. 30 recorded as unread | Read; reference file, synthesis and tables updated | ref_30.md, 01, 06 | C-08 | no |

The former I-6 (B-06) is now a minor point and the former I-7 is I-6. Confidence was also lowered to Medium for B-04, C-02 and D-03.

Final sweep: no source is marked as an error, so none remains in use.
