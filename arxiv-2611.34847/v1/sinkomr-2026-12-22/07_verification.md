# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked)

The figure-based findings were re-derived with a separate extraction from the PDF vector paths, with axis calibration read from the tick marks.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Okuyama et al., Appl. Surf. Sci. 398, 125 (2017) | none | could not open | — | stays unverified; no verdict rests on it |
| C-012 | Jepsen, phase retrieval tutorial (2019) | metadata | could not open | — | stays unverified; B-03 rests on the paper's equations |

Valid: C-001, C-002 (records matched; supporting quotations found again in the downloaded full texts, read at the passages concerned). C-003: record confirmed on retry; full title added; abstract only, so it stays unverified and D-07 stays Cannot Evaluate.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08 | capped Fig. 5 = bare ratio / witness | median 1.000, log sd 0.003 (without witness factor 1.026, 0.037) | Fig. 3(b) ratios against Figs. 4, 5 | yes |
| B-09 | capped \|T\| = \|K/(K+Gs)\| | rms 0.0005-0.0008; with cap term median 0.006-0.012 | Figs. 5, 6 | yes |
| B-09 | exact-form medians 12.8, 5.7, 1.5 | 12.79, 5.72, 1.48 | (K+Gw)(1/T2-1), 0.5-1.2 THz | yes |
| E-02 | black = two-layer - \|Re Gw\| | rms 0.032 mS; signed Re Gw 1.25 mS | Figs. 6(a), 8(a) | yes |
| E-02, synthesis | Fig. 8 vs Fig. 6(a) "about 4 mS" | maximum 4.96 mS at 1.34 THz | difference of curves | no; corrected |
| E-04 | near zero needs \|eta\| near 33 | \|eta\| 32; reproduces curve to 0.06 mS rms | Eq. (9) inversion, delta = 25 nm, κ ≥ 0 | yes |
| E-04 | real eta 3, 5, 6 peaks 38, 34, 31 | 38.6, 33.9, 31.7 | same inversion | yes; rounding corrected |
| E-04 summary | "24-38 mS peak" | 32-39 mS | same | no; corrected |
| B-03 | 0.68 mS per um; -0.95 mS witness | 0.679; 0.95 | 2π·10^12·2.634·10^-6/c = 0.0552 rad; ×(4.634/376.73) | yes |
| C-02 | 0.96-1.11, mean 1.033, sd 0.039, 42 % outside | same | Fig. 4 | yes |
| C-03 | 9, 20, >100 % | 8.8, 20, 114 % | 1.2/13.7, 5.95, 1.05 | yes |
| C-03, E-01 | Re shift median 4.8 %, max 9.3 % | 4.9 %, 9.3 % | Fig. 8(a) | yes |
| B-02 | D = 505.15 um, N = 3.633 | 505.15, 3.6326 | ND = c·12.242 ps/2; (N-1)D = c·4.436 ps | yes |
| C-07 | median changes -12, -18, -1 % | -11.9, -18.0, -1.0 % | bare-referenced rebuild | yes |
| D-04 | 0.80/0.49, 0.73/0.38, 0.98/0.94 | same | three windows | yes |
| Topic 4 | A639 Im Gs +35, -7 mS | +35, -7 | Fig. 6(b) at 0.4, 0.7 THz | yes |

A-03's synthetic 34 % was not rerun (not behind a Major finding).

Added checks. Additional A642 delays of about 0 to 0.1 ps keep Re Gs non-negative: median 1.05 to about 2 mS, and the orderings of median, amplitude, centre and width survive. From \|T\| alone the A642 median is at most about 2.1 mS. Witness Im Gs slope is -1.27 mS/THz against -0.95 predicted from Table I.

Sign convention (Topic 4): for a passive resonance with e^(-iwt), Im of the sheet conductance is negative below and positive above the resonance; Fig. 6(b) shows the reverse for A639. The reading is kept, worded as "appears".

## 3. Quotations

`build_claims.py --paper` compared all 39 claim texts: 37 exact; A-02 (line break in "two-layer") and C-07 not matched. Neither is behind a Major finding. C-07's quotation had "line-shape" for the paper's "lineshape"; corrected.

## 4. Consistency

Before the changes below, no mismatch was found between blocks, synthesis table and `claims.json`. `claims.json` was rebuilt from registry and blocks. One summary (E-04) disagreed with its own block (see section 2).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | "residual path difference" implies D is already handled | partly | answered with evidence (witness Im sign and size); wording states the assumption | — |
| B-04 | the 25 nm comparison is acknowledged to be dominated by the correction; orderings do not depend on it | no | severity lowered to Minor | Sec. VII, paragraph before Fig. 8 ("dominated by the correction"); Table I; delay test keeps every ordering |
| B-09 | Sec. V says the witness divides the cap only approximately; orderings unchanged | partly | answered; kept Major: the caveat does not say the cap term Sec. II E includes is left out, and Table II values change | — |
| C-01 | Sec. V tests Re Gs, consistent with zero | yes | none | — |
| C-02 | ±0.04 is the spread; \|T\| > 1 is not absorption | yes | none; kept Major, as the quoted range weakens a headline statement | — |
| C-03 | 3.6 % is an estimate for Re; Sec. VII median is 4.8 % | yes | none; "limits" is not met (max 9 %) | — |
| C-04 | Eq. (15) and all descriptors concern Re Gs | no | severity lowered to Minor | Sec. V, Eq. (15) and lead-in; Sec. VII (4.8 %, 6.9 %): neglect holds for Re, the quantity reported |
| C-06 | the interface shunt is 0.25 mS, below the floor | partly | severity lowered to Minor | Sec. V, "This drop corresponds to about 0.25 mS": about 2 % and 4 % at 90 and 60 nm |
| D-01 | ordering only is claimed; one specimen stated | yes | none; headline rule keeps Major | — |
| D-05 | films were measured through the cap | yes | none | — |
| D-06 | "in this set"; Sec. VI A limits the statement | yes | none; abstract and Sec. VIII still say "reproducible" | — |
| E-02 | a passive cap has Re ≥ 0, so two-layer lies above exact; only the size is used | no | severity lowered to Minor, confidence to Medium, wording changed; verdict kept for the measured witness term | Sec. VII, "size of the shift is \|Re σc δ\|"; Sec. VIII (4.8 to 6.9 %): size unaffected |
| E-04 | the witness-derived cap is the measured one; Sec. VII states the dependence | partly | answered; kept Major, Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 rated Major | Minor; delay test added | group_B, synthesis | B-04 | no |
| 2 | C-04, C-06 rated Major | Minor | groups B/C, synthesis | C-04, C-06 | no |
| 3 | E-02 rated Major, High; passive-cap reading missing | Minor, Medium; reading added | group_E, 05, synthesis | E-02 | no |
| 4 | Fig. 8 vs Fig. 6(a) "4 mS" | 5 mS | group_E, synthesis | E-02 | no |
| 5 | E-04 summary range; inversion not tied to the figure | range corrected; reproduction added | group_E, synthesis | E-04 | no |
| 6 | B-03 did not say the estimate might already be handled | assumption stated; witness Im evidence added | group_B, 05, synthesis | B-03 | no |
| 7 | B-09 did not answer Sec. V's caveat | answered | group_B | B-09 | no |
| 8 | C-06: Ref. 12's mechanism not marked as speculation | marked | group_C | C-06 | no |
| 9 | C-07 quotation; C-003 title | corrected | registry, citations, checklist, synthesis | C-07, D-07 | no |
| 10 | Appendix C stated a sign assumption the cascaded reproduction does not need | reworded | synthesis | E-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (D-07, Cannot Evaluate); C-004 (context for C-06; no verdict rests on it); C-012 (general practice on reference geometry in B-03 and Methods; the findings stand on the paper's equations).
