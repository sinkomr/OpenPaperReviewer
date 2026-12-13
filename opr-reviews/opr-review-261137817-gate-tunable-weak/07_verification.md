# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, including this phase, ran in one agent, as SKILL.md allows. The checks below were done by re-opening the sources and recomputing from the paper, not from memory of the earlier phases. The run was not resumed: the output folder did not exist at the start.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Saran Kumar Chaganti et al., APL 118, 142104 (2021) | abstract | could not open | n/a | Kept as unverified. A-09's verdict does not rest on it; the synthesis says the modulation-doping attribution is unverified. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (14 sources). All 15 records were checked with `scripts/verify_citations.py citations.json`: 15 matches. For C-006 and C-011 the script could not compare titles because of MathML in the Crossref record; compared by hand, the titles agree. C-007 carries a correction (C-015), opened: notation only.

Quotations from sources were re-checked against the downloaded texts: C-001 (arXiv:1905.07810, p. 5), C-002 (arXiv:1907.04496 abstract), C-003 (arXiv:1608.00323 p. 4, compared with the rendered page because the extracted text loses the equation), C-004 (arXiv:1909.06659 p. 9), C-005 (cond-mat/9602068 Sec. IV A), C-006 (arXiv:1903.01536 p. 3), C-007 (nature.com HTML), C-009 (arXiv:1811.04488 abstract), C-008, C-010 to C-014 (Crossref/OpenAlex abstracts), C-015 (nature.com HTML).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | sigma at 1.7 K = 1.29e-4 S (7.7 kOhm/sq) | 1.293e-4 S | 1.602e-19 x 2.16e17 x 37.37e-4 | yes |
| A-05 | two-point alpha 0.048 | 0.0476 | ln(37.37/47.80)/ln(1.7/300) = -0.246/-5.17 | yes |
| A-05 | sigma at 300 K 2.11e-4 S | 2.113e-4 S | 1.602e-19 x 2.76e17 x 47.8e-4 | yes |
| A-07 | 7.8e-5 S (12.8 kOhm/sq) | 7.81e-5 S | 1.602e-19 x 1.70e17 x 28.66e-4 | yes |
| A-08 | +62% n, +67% mu | 62.4%, 66.8% | 2.76/1.70, 47.80/28.66 | yes |
| B-05 | B_phi(1.7 K) 0.013 T | 0.0131 T | 1.0546e-34/(4 x 1.602e-19 x (112.1e-9)^2) | yes |
| B-05, E-03 | B_so(1.7 K) 0.105 T; ratio 8.0 | 0.105 T; 8.01 | hbar/(4e (39.6e-9)^2); (112.1/39.6)^2 | yes |
| B-05 | kF l about 3 (3.3 e^2/h) | 3.34 | 1.293e-4 / 3.874e-5 | yes |
| B-03 | (mu B)^2 at 4 T = 2.2e-4 | 2.19e-4 | (37e-4 x 4)^2 | yes |
| B-06 | unweighted p 1.317; weighted 1.21; log-log 1.28; local 1.36/1.25/1.17 | 1.317; 1.2085 (chi2 8.99); 1.279; 1.362/1.252/1.165 | least squares on the four quoted (T, Lphi, error) points | yes |
| B-07 | L_T about 28 nm (1.7 K), 8 nm (20 K) | 28.7 nm; 8.4 nm | sqrt(1.0546e-34 x 1.83e-4/(1.381e-23 x T)) | yes |
| D-02 | B_phi 0.071 T (0 V), 0.036 T (4 V) | 0.0713, 0.0361 T | hbar/(4e L^2), L = 48.05, 67.54 nm | yes |
| D-03 | Lphi^2 ratio 1.976; sigma ratio 1.98 | 1.9758; 1.9796 | (67.54/48.05)^2; 0.097/0.049 | yes |
| D-03 | D = 1.83 cm^2/s; Einstein estimate 2.4 cm^2/s (m* = 0.3) | 1.832; 2.44 | (48.05e-9)^2/12.6e-12; 4.9e-5/(e^2 x 0.3 m_e/(pi hbar^2)) | yes |
| D-04 | Lphi ratio 1.406 vs sqrt(sigma ratio) 1.407 | 1.4056; 1.4070 | 67.54/48.05; sqrt(1.9796) | yes |
| D-05 | AAK tau_phi about 24 ps and 12 ps | 24.2 ps; 12.3 ps | hbar g/(kB T ln g), g = 1.265, 2.504, T = 1.7 K | yes |
| D-07 | Eq. (8) ratio 1.00 | 1.0016 | 1.9796 x sqrt(0.2349/0.9178) | yes |
| D-07 | Eq. (8) magnitude 190-270 nm; ref. 26 form 47-67 nm (m* 0.2-0.4) | 188-266 nm; 47-67 nm | Eq. (8) at g = 1.265; ref. 26 Eq. (3) prefactor 1/4 | yes |
| D-07 | Fig. 5(d) line slope about 400 nm/mS, intercept about 29 nm | 404 nm/mS; 28.8 nm | read points (0.049, 49), (0.097, 68) | yes (read from plot) |
| E-03 | B_so/B_phi 1.55 (0 V), 2.31 (4 V) | 1.554; 2.308 | (48.05/38.54)^2; (67.54/44.46)^2 | yes |
| E-04 | expected tau_so 8.1 and 5.5 ps; ratio 0.70-0.75 | 8.09, 5.46 ps; 0.705, 0.751 | 12.58 x (38.54/48.05)^2; 12.6 x (44.46/67.54)^2 | yes |
| E-05 | L_so ratio 1.19 vs 1.15 | 1.192; 1.154 | sqrt(1.976 x 4.1/5.7); 44.46/38.54 | yes |
| E-06 | alpha_R ratio 0.87 | 0.867 | 38.54/44.46 | yes |
| Topic 3 | kF 7.5e8 m^-1; lambda_F 8.4 nm | 7.45e8; 8.43 nm | (3 pi^2 x 1.40e25)^(1/3); 2 pi/kF | yes |
| Topic 4 | Delta n at 4 V about 1e13 cm^-2 (not used in a verdict) | 9.9e12 | 9 x 8.854e-12/20e-9 x 4/e (assumed eps = 9) | yes |

## 3. Quotations

All 40 claim texts in `claims.json` were compared by script with the paper's extracted text, ignoring symbols that pdftotext drops (φ, ±, ⊥, τ, σ). 39 matched directly. E-01 matched once the page number inserted by the page break was allowed for. Locations were checked by hand for all headline claims.

## 4. Consistency

`claims.json` was generated from the registry and the Phase 3 verdict blocks, and the synthesis Appendix A was compared with it line by line. No claim differs in verdict, severity or confidence. Counts: 19 Supported, 12 Partially Supported, 2 Unsupported, 4 Contradicted, 3 Cannot Evaluate, the same in Appendix A and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-06 (Critical) | The ILP fit is linear-Rashba but the band may have cubic terms, so L_so need not equal hbar^2/(2 m* alpha_R); also tau_so, not L_so, is the conventional figure of merit. | Yes. The paper itself adopts the linear limit (Eq. 3 "linear-SOC limit", Eq. 9), so its own framework is the one applied. Within it the inference from tau_so alone is invalid, and L_so points the other way. Confidence kept at Medium because the L_so values themselves are uncertain (E-03). | none |
| E-07 (Critical, Cannot Evaluate) | Fig. S5 shows the tau_so-1/tau_tr linearity. | Yes. The verdict is Cannot Evaluate because Fig. S5 was not supplied; no negative judgement is made. | none |
| E-03, B-05 (Major) | ILP with linear SOC differs from HLN; with these parameters ILP may give no minimum; the fits shown match the data. | Partly. The review cannot re-run the ILP closed form without Supplementary Note 2, and says so (Appendix C). It relies on the WAL criteria stated in the paper's own sources [C-004, C-005] and on the paper not showing the window below 0.1 T. Verdicts are Partially Supported (not Contradicted) with Medium confidence for this reason. | none |
| D-07 (Major, Contradicted) | The "AAK fit" in Fig. 5(d) is a phenomenological linear fit motivated by the AAK proportionality Lphi proportional to sigma; the log factor is slowly varying. | Yes. Over g = 1.26-2.50 the log factor changes by a factor of 3.9, which cancels the sigma dependence. The measured Lphi scales as sigma^(1/2), and the fitted line has a large intercept the AAK form lacks. | none |
| D-05 (Major, Contradicted) | A gate-independent tau_phi means the e-e rate is set by T, not by D, as in the Nyquist picture. | Yes. In AAK the Nyquist rate depends on conductance through 1/g ln g [C-003]. Constancy across a factor-2 change in sigma is not that dependence. The Medium confidence reflects that AAK is near the edge of validity at g of about 1-2.5. | none |
| D-08 (Major) | The temperature exponent supports e-e dephasing independently. | Yes. That is the narrower form the review accepts (Partially Supported). | none |
| E-01 (Major) | "Presence of SOC" was meant as "DP-type SOC rather than EY". | Partly. Even so, the comparison is in missing Note 2 and the main text calls the difference "slightly". The conclusions' wording, "presence of SOC", is what is judged. | none |
| A-09 (Major) | The paper says only "consistent with", which is true. | Yes. Verdict Partially Supported rather than Unsupported, for this reason. Severity Major follows the rubric rule for a headline claim that holds only in narrower form. | none |
| F-04 (Major) | The demonstration of electrostatic control of WL is the main point and it stands. | Yes. That is the narrower form accepted. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase 1 first gave the uncited closed-form paper's author as a placeholder name | Replaced with the authors from the opened arXiv record (Marinescu, Weigele, Zumbühl, Egues) | 01_checklist_and_references.md | none | no |
| 2 | Group C first mentioned refs. [10] and [17] as textbook support without opening them | Mention removed; no outside source needed | 03_scrutiny/group_C.md | C-02 | no |
| 3 | E-06 first wrote the L_so expression with a specific numerical factor | Rewritten as a proportionality, which is what the argument needs | 03_scrutiny/group_E.md | E-06 | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error; C-008 is unverified and is labelled so wherever it appears).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. [19], abstract only). It is attached to the paper's statement that modulation doping in ALD-capped SSO was previously reported (A-09). No verdict rests on its content.
