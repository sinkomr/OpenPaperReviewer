# Verification log

Done in a fresh context: yes
Web access: yes (partial: some hosts blocked by network policy)

## 1. Sources

Record lookup on `citations.json`: 13 match, 1 has no DOI or arXiv identifier (C-003, read at OSTI). The year mismatch first reported for C-009 (arXiv 2019, proceedings 2020) was cleared by giving the proceedings DOI.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Brouwer et al. 2022 ([14]) | full_text (arXiv v1) | error | other: the review said no Q requirement is given for DMRadio-50L; this source states the 50L experiment can use Q of about 10^6 | statement fixed; F-07 re-judged |
| C-004 | Hilbert and Clarke 1985 | metadata | could not open | — | stays unverified |
| C-010 | Falferi et al. 1994 | abstract | could not open (statement not addressed) | — | stays unverified |
| C-011 | Vinante et al. 2002 | metadata | could not open | — | stays unverified |
| C-013 | Tesche and Clarke 1979 | metadata | could not open | — | stays unverified |
| C-014 | Bardeen et al. 1959 | metadata | could not open | — | stays unverified |

Valid: C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-012 (8 sources).

Re-checked in this phase:
- C-002: accepted manuscript re-fetched; input couplings 277 and 245 pH, no 690 pH or 104 pH. It also describes the first-stage SQUIDs as having built-in self-feedback (added to C-01).
- C-006 and C-008: abstracts re-read through OpenAlex; quotations agree.
- C-007: Eq. (6) re-read; the recorded quotation did not show the statement and was replaced.
- C-001: Table II and Sec. I re-read in the stored text.
- C-009: quotation re-read in the stored text.

For F-07 a web search also surfaced a meeting abstract (meetings-archive.aps.org) and a status report (scipost.org); both hosts are blocked, neither was opened, and neither is used. arXiv:2607.05771 was opened in the same search, gives no Q number and is not cited.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | (Lr/Mr)² = 78.3; RSQ −5.6 to +8.1 mΩ | 78.29; scale 50.9 mΩ | (609.2/68.85)²; × 0.65 | yes |
| C-01 | intrinsic term 0.1–12 µΩ | 0.12–11.6 µΩ | (1.5617e6 × 690e-12)² / Rd | yes |
| C-01 | filter swing 14 % | 14 % | 1171/9.7e5 = 1.21 mΩ; −0.07 to +0.10 mΩ on it gives Q 1.03e6 to 8.9e5 | yes |
| D-01 | peaks 31, 23, 6 µΦ0/√Hz | 31.1, 22.7, 6.1 | Eq. (4) with Table I | yes |
| D-02, D-03 | 1.25 of 1.50; Teff·R 4.22, 3.51 K mΩ; 1.20 | same | 2.0/1.6; 7.2/4.8; 7.2×0.586, 4.8×0.732 | yes |
| D-03 | SV 2.3e-25; back-action 7e-32 to 7e-30 V²/Hz | 2.33e-25; 6.8e-32 to 6.8e-30 | 4kB×4.22e-3; (68.85/609.2)² ω² Min² × 11 kB (0.3 K)/Rs | yes |
| A-03 | decades differ by 10 %; 6.7–10 nV per µΦ0 | 1.10; 6.6–10 | 600 dpi render, tick positions | yes |
| B-04 | 0.16; 1.1–1.5e-6 | 0.157; 1.11–1.52e-6 | 0.28/1.79; (0.275–0.379 Hz)/248552 | yes |
| B-03 | 2.2 standard uncertainties | 2.2 | (1.99−1.79)/0.09 | yes |
| D-04 | more than 15 times in power | 14–27 | (23/6.07)², (31/6.07)² | no, corrected |
| D-07 | falls by 1.5–1.75 | 1.45–1.74 | 3.51/2.42, 4.22/2.42 | corrected to 1.45–1.75 |
| C-02 | +7.9, −6.0 mΩ; ±2.6 mΩ | 7.9, −6.0; 2.5 | 50.9 × 0.156, 0.117, 0.05 | yes (rounding) |

## 3. Quotations

`build_claims.py` compared all 33 claim texts with the paper text: 28 exact, 1 as words only (C-05), 4 not found (A-03, B-02, B-03, F-01). The five were compared by hand with the text: the differences come from hyphenation, column and page breaks and symbols. No correction needed.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. F-07 was changed in its block, the synthesis (Sec. 2, 3, 6, 9, Appendix A) and `claims.json`. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The quantity is called an "effective" input impedance; it may include feedback built into the SQUID. | partly | answered with evidence: built-in self-feedback noted (C-002); the filter result and the introduction's "SQUID's dynamic input impedance" remain. Major kept | — |
| D-01 | Min is a chip value cited to [28]; a smaller value only raises Teff, and no conclusion needs the exact number. | yes, for the excess over 307 mK | none. The quoted values are themselves the headline claim and lack a source. Major kept | — |
| D-02 | The claim states only a dependence, and damping is expected to produce one. | partly | answered: the expected 1.25 ratio is stated; one run per point and no uncertainty remain. Major kept (rubric: headline claim standing only in narrower form) | — |
| D-03 | The wording is "possible contribution", one of several explanations listed. | yes | none; Sec. IV drops "possible" and the dependence is mostly damping. Major kept | — |
| F-07 | Q of 1.5–2.0e6 is above what the cited programme paper states for DMRadio-50L. | no, the review said no requirement was given | verdict changed to Supported | Sec. IV cites [14], which gives about 1e6 for DMRadio-50L; Fig. 3 shows Q ≥ 1.5e6 at all bias points. The 2e6 of Sec. I refers to the GUT-scale search |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No Q requirement is given for DMRadio-50L" was wrong: [14] gives about 1e6 | F-07 re-judged; finding I-4 removed | group_F.md, 06_synthesis.md, 05_methods.md, ref_14.md, ref_37.md, citations.json, claims.json | F-07 | yes: Partially Supported (Major) to Supported |
| 2 | C-01 did not mention self-feedback of the SQUIDs in [28] | added | group_C.md, 06_synthesis.md, citations.json | C-01 | no |
| 3 | D-02 reading did not say what is expected from damping | added | group_D.md | D-02 | no |
| 4 | D-04 and D-07 ratios slightly off | corrected | group_D.md, 06_synthesis.md | D-04, D-07 | no |
| 5 | C-007 quotation did not show the statement; C-009 identifier | replaced | citations.json | D-03, F-04 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the wrong statement about [14]. No source was removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (premise of the range of the average inductance, C-05); C-010 (F-03, the f² statement); C-011 (F-02); C-013 (original back-action reference; the formula used in D-03 comes from C-007); C-014 (E-03 context; no verdict rests on it).
