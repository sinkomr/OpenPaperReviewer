# Verification log

Done in a fresh context: yes (a separate agent that had the skill, the review folder and the paper's work folder, and had not seen the reasoning behind Phases 0 to 6)
Web access: yes (arXiv abstract pages and PDFs, Crossref through `verify_citations.py`)

Order of work: `citations.json` was built first and checked with `verify_citations.py` (10 of 10 records match; the only notice is a correction on the record of C-010); `build_claims.py --paper` matched 29 of 29 claim texts exactly and wrote `claims.json`; the judgement steps came after. Both scripts were run again after the corrections below (same result).

## 1. Sources

Opened in Phase 7: the arXiv PDFs and abstract pages of C-001 (2508.09481), C-002 (2110.14172), C-003 (1905.12388) and C-004 (2605.03876), compared with the text of each recorded quotation. The Supplemental Material of C-001 was not opened. C-004 was read at abstract level (title, abstract and first page).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kealhofer et al., PRL 135, 206303 (arXiv:2508.09481) | full_text | error (corrected) | other | Phase 3 (B-04) put the word "defies" in quotation marks; the source says the triangles "defy the interpretation of the integral … as the system's entropy". B-02 said the 1.7 sensitivity ratio was "matched to its experiment"; the source says "similar to the experiments". Both wordings fixed in `03_scrutiny/group_B.md`; the argument is unchanged. All other statements attached to C-001 were checked and hold, including "When both leads are heated, the triangle disappears.", the ln 4 bonding/antibonding feature at t_c = 5.8 µeV, "a manifestation of Pauli blockade" and the sentence naming the detector's differing sensitivities. |
| C-002 | Child et al., Entropy 24, 417 (arXiv:2110.14172) | full_text | error (corrected) | unsupported | A-03 said C-002 names thermal equilibration as "the main experimental requirement". The source names full thermal equilibration as one requirement, balanced against the advantage of very local heating, and gives a constant chemical potential as the main challenge. A-03 now says "one requirement". The A-03 verdict does not depend on it. |
| C-005 to C-010 | Refs. 22, 24, 28, 32, 41, 42 of the paper (record only) | metadata | not opened | – | These sources were named in the review (A-08, D-01, D-03, checklist P-28, synthesis) but were missing from the citations table. They were added with status `unverified`. None sits behind a Critical or Major finding or a Contradicted verdict, so they were not opened; the statements that touch them (J ∝ t_c², the 2√2 t_c splitting, the singlet–triplet scale in (0,2)) are marked in the review as resting on the paper's own derivation and general knowledge. C-010 has a correction notice on its record, not read. |

Valid: C-003, C-004 (2 sources). C-003 supports the quoted δT ≈ 50 mK (30 mK equally accurate) and the 5 % of k_B ln 2 accuracy. C-004's abstract supports only "capacitively coupled dots; microstate counting applies at weak dot–reservoir coupling", which is all the review uses it for (G-01, A-07). In C-004's own experiment the dot–reservoir coupling is Γ ≈ 0.5 k_B T, which the review does not claim otherwise.

Record check of the paper itself: the arXiv listing (opened again) shows v1 only, comment "21 pages, 5 figures, Supplementary Materials 16 pages, 7 figures", no withdrawal or notice, as 00_extraction.md says.

## 2. Numbers

Every figure the two Major findings rest on, plus the others the review derived at random. Scripts: `sim/t1.py` and `sim/t2.py` were rerun without change; the J = 58 µeV and other values were recomputed independently in Python from first principles (kB = 86.173 µeV/K).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 / I-1: equal sensitivity, ε = 100 µeV, t_c = 6.9 µeV, 230 and 480 mK | Ω = 2.400 against 2.405 | 2.400 against 2.405 | `t2.py`, equal-g column | yes |
| B-02: equal sensitivity, ε = 0 | 4.085 against 4.088 | 4.085 against 4.088 | `t2.py` | yes |
| B-02: g_L/g_R = 1.2, ε = 50 µeV | Ω = 2.64 against 3.16, −0.18 k_B | 2.639 against 3.159 | ln(2.639/3.159) = −0.180 | yes |
| B-02: g_L/g_R = 1.5, ε = 50 µeV | Ω = 2.00, −0.46 k_B | 1.995 | ln(1.995/3.159) = −0.459 | yes |
| B-02: g_L/g_R = 1.2, ε = 250 µeV | 2.14 against 2.02, +0.06 | 2.139 against 2.021 | ln(2.139/2.021) = +0.057 | yes |
| B-02: normalising by one dot, ε = 0 | 4.09 to 4.70, +0.14 | 4.088 to 4.703 | ln(4.703/4.088) = 0.140 | yes (an assumed normalisation; with the actual step height, the average, ε = 0 is unchanged) |
| B-02 (new in Phase 7): sensor-amplitude ratio at the Fig. 3 setting | not stated before ("not known") | steps 0.011 and 0.015 e²/h, ratio 1.35 (1.35 for the 0 nA curve, 1.37 for 10 nA) | Fig. S5(a) at 400 dpi: blue and red averaged curves digitised in three plateau regions, one common slope (2.7 × 10⁻⁵ e²/h per pixel, i.e. a straight background) and separate offsets; step = difference of the offsets | added as evidence; it assumes a linear sensor response and a straight background, so it is a reading, not a measurement; the Fig. 5 settings are not covered |
| A-06 / I-2: k_B T̄_e from 200 mK and 300 mK | 30 µeV (350 mK) | 30.2 µeV | 0.350 K × 86.173 µeV/K = 30.16 µeV; for 40 µeV, T̄_e = 464 mK, so T_e,0 + T_e,1 = 0.93 K | yes |
| A-06: Fig. 1(c) temperatures | 0.22 K and 0.48 K (±0.03) | 0.23 K (0 nA) and 0.48 K (10 nA; L 0.462, R 0.493) | 400 dpi crop of Fig. 1(c) digitised; axis calibrated on tick marks (417 px/K); mean (0.23 + 0.48)/2 = 0.355 K = 30.6 µeV | yes |
| A-03: Fig. 1(c), L and R at 10 nA and 20 nA | about 0.02 K at 10 nA; about 0.05 K at 15–19 nA; 0.12 K at 20 nA | 0.03 K at 10 nA; 0.13, 0.05, 0.05, 0.12 K at 15, 16, 17, 19 nA; 0.12 K at 20 nA (0.844 and 0.965 K) | same digitisation | partly: the 15–19 nA range was understated; fixed to 0.05–0.13 K (A-03 block). The 10 nA difference is within the stated ±0.03 K |
| D-03 / I-2: model Ω for J = 58 µeV (singlet at −J, three triplets at 0) | 2.59 at 30 µeV; 3.10 at 40 µeV; 3.40 at 50 µeV | 2.588; 3.101; 3.405 | Ω = exp(S) with p ∝ exp(−E/k_B T) over four levels | yes |
| D-03: T-averaged value, 220–480 mK, J = 58 µeV | 2.48 (350 mK alone: 2.59); lowers the model by about 4 % | 2.482 (2.588) | mean of S(T) over 2001 temperatures between 0.22 and 0.48 K; 2.482/2.588 = 0.959 | yes |
| D-03 / F-01: gap between data (Ω = 3.4) and model | 0.32 k_B (average, stated temperatures); 0.3 k_B (2.5–2.6); 0.09 k_B (40 µeV); 0.08 k_B (theory line 3.15) | 0.316; 0.27; 0.092; 0.076 | ln(3.4/2.48); ln(3.4/2.59); ln(3.4/3.10); ln(3.4/3.15) | yes |
| D-03: E_C − E_Cm implied by J = 58 µeV | 3.05 meV | 3.047 meV | 4 × 210.2²/58 | yes |
| D-01: J at t_c = 6.5 µeV | 0.063 µeV | 0.0626 µeV | 4 × 6.5²/2700 | yes |
| E-03: Ω of the five-state manifold at k_B T = 40 µeV | 4.8 (14.4 µeV), 3.8 (33.7 µeV) | 4.75, 3.84 | levels −√2 t_c, 0, 0, 0, +√2 t_c | yes (a full 16-state model gives 4.76 and 4.12; the review does not rest on the second) |
| A-05: ΔT = α Δθ/k_B | 317, 216, 240 mK | 316–319, 215–217, 239–242 mK | 91, 62, 69 meV/V × 0.299 and 0.302 mV ÷ 86.173 µeV/K | yes |
| A-07: bound on hΓ from the noise floor | 100–300 neV (0.13 µeV at 188 mK, 0.2–0.3 µeV at 30–40 µeV) | 130 neV; 242 and 320 neV; all 0.8 % of k_B T_e | 0.001 × 8 × k_B T; formula G = (e²/h) hΓ/(8 k_B T_e) reproduces 0.052 e²/h for hΓ = 6.75 µeV, 188 mK (Fig. S2(b) peak 0.053) | yes |
| B-01: α_δ and α_ε in Table S1 (six rows) | agree to rounding | 90.8/68.6, 81.8/40.0, 91.0/70.0, 110.7/68.7, 83.6/64.0, 96.0/64.0 against 91/69, 82/40, 91/70, 111/69, 84/64, 96/64 | Eqs. S2, S3 | yes |
| F-01 / E-01 / E-02: Fig. 5(a) readings | red points ln 4.4, 3.8, 3.9, 3.6, 3.4 for \|ε\| ≤ 0.1 meV; model peak ln 4.65; data 0.17 k_B below the model at ε = 0; blue ln 2.3–2.6 near ε = 0; data 0.15–0.3 above the models for −0.35 < ε < −0.1 meV | Ω 4.40, 3.87, 3.91, 3.65, 3.38 (ε = −0.10, −0.05, 0, 0.05, 0.10); model 4.65; ln(3.91/4.65) = −0.17; blue 2.40–2.60; above the model by 0.12–0.29 (red, −0.25 to −0.1 meV) and 0.15–0.21 (blue) | 400 dpi crop digitised; axis calibrated on tick marks (343 px per unit of ln Ω); the model curves read from the dashed and dotted line pixels | yes (the upper end of "0.3" is reached only at one red point) |
| F-01 / D-03: Fig. 4(f) plateau | data ln 3.4 (3.3–3.5), theory ln 3.15, plateau between triple points ln 2.0 | 3.43, 3.14, 2.0 | 400 dpi crop, log axis (234 px per unit of ln Ω) | yes |
| F-01 / E-03: Fig. 5(c) readings | red peak ln 5.0–5.6 (model 5.5); blue ln 3.2–4.0 (model 4.5); red (0,2)-side ln 1.3–1.5; some points below ln 1 (ln 0.85) | 5.5, 5.0, 5.0, 4.7, 4.4; blue 3.1–4.0, model 4.4; red 1.34–1.54; lowest blue point Ω = 0.86 | 400 dpi crop, axis 240 px per unit of ln Ω | yes |

## 3. Quotations

All 29 claim texts were matched against the paper's text by `build_claims.py` (29 exact, none missing) and again by hand, fragment by fragment where a text uses "…". Locations were then compared with the pages of the PDF, fragment by fragment. Mislocated: A-06 (stated p. 7, text on p. 6), B-01 (stated p. 5, on p. 6), B-03 (stated p. 4, on p. 3), D-01 (stated p. 7, on p. 8), E-05 (the abstract sentence runs from p. 1 to p. 2); the B-02 argument and its two quotations are on p. 6 (stated p. 5 in the block and the synthesis). All were corrected in `02_claims_registry.md`, `00_extraction.md`, `03_scrutiny/group_A.md`, `group_B.md`, `group_F.md` and `06_synthesis.md`.

Quotations from the paper in the Critical and Major findings (B-02, F-01) were located by hand: p. 1 (abstract), p. 2 (abstract, "quantitative agreement"), p. 6 ("the fixed detuning keeps…", "directly tracks changes in the total occupation"), p. 10 (Discussion), p. 13 (Methods parameters, g_L = g_R), p. 28 ("slightly different sensitivity"). A mechanical match of every quoted string in all phase files against the paper and the four sources left 29 unmatched strings. By hand, most are symbol or notation differences (subscripts, Δ, k_B), pairings of two quotations by the matching expression, one page break inside a sentence of C-001 (verified at its lines in the PDF text), the arXiv comment line (verified on the arXiv page) and the run request quoted in `prompt.md`. Two were not verbatim and were fixed: "approaching ln 4" (the paper says "approaching ΔS(ε) = k_B ln 4"; E-01, the synthesis, the checklist) and a table cell in `04_references/ref_4.md` that merged the sentence with its reference numbers. Quotation marks around "defies" (B-04) were fixed as described in section 1. The recorded quotations of C-001 to C-004 are verbatim in the PDFs' text (page-break artefact in one, checked).

Not matched and not checked beyond this: nothing else belongs to a Critical or Major finding.

## 4. Consistency

Each of the 29 claims has the same verdict, severity, confidence and tier in its scrutiny block, in Appendix A of `06_synthesis.md` (compared row by row by program) and in `claims.json` (built from the registry and blocks). No differences. The headline table in section 9 of the synthesis agrees with the blocks (B-02 and F-01 established in part; B-05, D-05, D-06, E-05 established). The counts in the group summaries and the checks of `build_claims.py` (18 Supported, 10 Partially Supported, 1 Unsupported; 2 Major, 9 Minor) agree.

One dependency noted, not a difference: E-03 and E-05 rest on ε-resolved cuts of the kind that B-02 says are exposed to unequal sensor sensitivity. They stay Supported (Medium): they rest on the sign of the change and on the difference between two t_c settings taken with one sensor, and the same two-electron plateau (ln 4 at ε > 0) is reproduced in both data sets. The size of the effect for the N_tot = 2 cuts was not computed; the synthesis now says so (section 3.2, I-1).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | (1) At fixed ε the left–right distribution depends only on N_tot (p. 6) and the sensor sees N_tot. (2) The sensors differ only "slightly" (Supplementary Note 3). (3) Each transition is normalised by its own fitted step height (Supplementary Note 6), and the data reproduce the integer degeneracies (Figs. 3, 4(c), 4(i)) to about 0.1 k_B, so the protocol works in practice. (4) Fig. 2 shows exact agreement with the Gibbs entropy. | Yes. (1) is answered in the block: the distribution at fixed N_tot depends on T_e, and Eq. (2) is a T_e derivative; I reran the calculation. (2) The block says no number is given; Phase 7 added a reading of Fig. S5(a), a step ratio of about 1.35 at the Fig. 3 setting, inside the assumed range 1.2–1.5. (3) The block already restricts the claim to ε = 0 and far-detuned traces, where the integer values are exactly what is expected; those are the traces unaffected by the effect, so they do not test it. (4) Fig. 2 uses g_L = g_R (Methods p. 13). | none (answered with added evidence) | Not a lowering. The verdict stays Partially Supported: Fig. 2 and Methods p. 13 (g_L = g_R) show that the validation covers only equal sensitivity; the conclusions at ε = 0 (Figs. 3, 4) stand. |
| F-01 | "Quantitative" refers to the thermally weighted state counts, which agree to 0.05–0.1 in ln Ω (Figs. 3(d), 4(c), 4(f), 4(i)); the theory lines are drawn with t_c from the fits, T_e from Fig. 1(c) and the lever arms of Table S1; a 0.1–0.3 k_B difference in the T-sensitive features is within the scatter and the extraction of the temperature average. | Yes, in the block: the parameters of the theory curves are not stated for Figs. 4 and 5 (Methods p. 13 lists only the Fig. 2 values), the stated 40 µeV does not follow from the paper's temperatures (30 µeV), no ΔS value has an uncertainty, and specific differences are listed (Fig. 4(f) plateau, Fig. 5(a) displacement and offsets, Fig. 5(c) points below ln 1). The block also gives the authors' best case under "Strongest reading". | none | Not a lowering: Methods p. 13 and the captions of Figs. 4 and 5 give no parameters for the curves; p. 6 gives k_B T̄_e ~ 40 µeV. |

Re-rating on the rubric's tests alone, as if the ratings had not been seen:
- B-02: if the finding is right, the headline claim "correctly probed with only a single charge sensor" holds only for equal sensitivities and for ε = 0 or far-detuned traces; it must be narrowed, and the narrower form stands. That is the Major test. The paper states no such condition, so the "limitation the paper states" cap does not apply. Result: Major, unchanged. It cannot be Critical (a narrower form stands) and is not Minor (the abstract's unconditional wording does not stand as written).
- F-01: if the finding is right, "quantitative agreement" must be narrowed to agreement of state counts (about 0.1 k_B) with qualitative agreement elsewhere, or given the parameters and uncertainties it lacks; the headline results (D-05, D-06, E-05) survive. That is the Major test; a missing uncertainty alone would be Minor, but here the abstract's wording itself does not stand and a specific difference of 0.3 k_B follows from the paper's own temperatures. Result: Major, unchanged.

No change of verdict or severity was made.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "defies" in quotation marks; "matched to its experiment" (C-001) | "defy"; "similar to the experiments" | `03_scrutiny/group_B.md` | B-02, B-04 | no |
| 2 | C-002 overstated as "the main experimental requirement" | "one requirement" | `03_scrutiny/group_A.md` | A-03 | no |
| 3 | Fig. 1(c) difference at 15–19 nA understated (about 0.05 K; digitised 0.05–0.13 K) | range given | `03_scrutiny/group_A.md` | A-03 | no |
| 4 | Six sources named in the review missing from the citations table; header said `all` while `run.json` said `partial` | C-005 to C-010 added as unverified; header, section 6 and Appendix B of the synthesis say `partial`; C-001 and C-002 listed as corrected | `citations.json`, `06_synthesis.md` | none | no |
| 5 | Page references: A-06, B-01, B-02 argument, B-03, D-01, E-05, Eq. (2), the k_B T̄_e text | corrected to the PDF pages | `02_claims_registry.md`, `00_extraction.md`, `03_scrutiny/group_A.md`, `group_B.md`, `group_F.md`, `06_synthesis.md` | A-06, B-01, B-02, B-03, D-01, E-05, F-01 | no |
| 6 | Quotations not verbatim: "approaching ln 4"; reference-number run-on in a table cell | exact wording | `03_scrutiny/group_E.md`, `06_synthesis.md`, `01_checklist_and_references.md`, `04_references/ref_4.md` | E-01 | no |
| 7 | B-02 gave no estimate of the sensor ratio; E-03 and E-05 exposure to it not mentioned | Fig. S5(a) reading added (ratio about 1.35, assumptions stated); note on E-03 and E-05 added to I-1 | `03_scrutiny/group_B.md`, `06_synthesis.md` | B-02 | no |
| 8 | Block lengths above the rubric's limits (D-03 446 words, limit 350; B-02 over 600 after the addition) | shortened without changing a number or a finding | `03_scrutiny/group_B.md`, `group_D.md` | B-02, D-03 | no |
| 9 | Q-7 cited p. 5 for a sentence that is on p. 28 | location fixed | `00_extraction.md` | none | no |

Final sweep: after corrections, a search of every phase file (00 to 06, scrutiny blocks and reference files) for "defies", "main experimental requirement", "matched to its experiment", `"approaching ln 4"`, "all" in the citation-verification row and the old page references found no remaining use of a source or statement marked as an error. `build_claims.py` was rerun after the changes: 29 exact, 0 problems.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. 22), C-006 (ref. 24), C-007 (ref. 28), C-008 (ref. 32), C-009 (ref. 41), C-010 (ref. 42; correction notice on its record, not read). They back only background statements (J ∝ t_c², the 2√2 t_c splitting, the singlet–triplet scale in (0,2), the benchmark for the t_c fit in P-28) in D-01, D-03, A-08 and the checklist; no Critical or Major finding and no Contradicted verdict rests on them. C-004 was read at abstract level (confirmed for what the review uses it for). The Supplemental Material of C-001 was not opened.

Limits of this check: figure values were read from crops by eye or by digitising pixel positions (typical uncertainty ±0.05 in ln Ω; the Fig. S5(a) ratio assumes a linear sensor response); the sensitivity ratio at the Fig. 5 settings is not available; no raw data were available.
