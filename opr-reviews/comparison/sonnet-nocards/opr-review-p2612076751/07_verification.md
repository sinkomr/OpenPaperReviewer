# Verification log

Done in a fresh context: no. No sub-agent tool was used in this run, so Phase 7 was done by the same agent, in the same context, that wrote phases 0-6. The independence the method asks for was therefore not achieved; the checks below were done mechanically where possible (scripts, recomputation) to compensate.
Web access: yes

## 1. Sources

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Al-Sawai et al., PRB 82, 125208 (2010) [16] | metadata | could not open (paywalled; no open copy) | none | E-02 recorded as Cannot Evaluate; F-02 Supported with Low confidence and marked unverified |
| C-009 | Joshi et al., Heliyon 5, e01155 (2019) [53] | metadata | could not open (publisher host not reachable from this run) | none | not relied on for any verdict; listed as unverified |
| C-010 | Mansur et al., RSC Adv. 15, 38562 (2025) [54] | metadata | could not open (publisher host not reachable from this run) | none | not relied on for any verdict; listed as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Each was opened and the statement the review attaches to it was checked against the text. C-005 and C-007 were read at abstract level plus targeted passages; C-001 to C-004 and C-006 were read at the passages relevant to the cited statements, not page by page.

Record checks: `scripts/verify_citations.py` on all 62 of the paper's references with a DOI found by Crossref text search: 58 matched on first run, 3 were rate limited (HTTP 429) and matched on retry, 1 flagged first author for [45] because the PDF text prints "Popovi" without the accent (the record is the right work). On `citations.json` the script matched C-002 to C-009; C-001 and C-010 were rate limited in that run and had matched earlier in the reference check. No correction or retraction notice was reported for any record.

Neither Contradicted verdict (C-03, D-12) nor any Critical severity rests on an unverified source: C-03 rests on Fig. S4(c) and D-12 on Sec. IV and Fig. S6 of the paper itself. The Major verdicts that cite sources (D-06 and D-09 on C-001) rest on an opened source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | Dy -6 %, Pt +5 %, Sb +1 % | -6.1 %, +5.0 %, +1.1 % | 31.3/33.33 - 1; 35/33.33 - 1; 33.7/33.33 - 1; sum 100.0 | yes |
| A-03 | slope 0.0843 per K; C = 11.9; mu_eff 9.7 muB; expected 1/chi(300 K) = 23.2 | 0.0843; 11.86; 9.74; 23.18 | (26.5 - 1.2)/300; 1/0.0843; sqrt(8 x 11.86); (300 + 14)/13.55 | yes (figure readings good to a few percent) |
| A-04, A-06 | free-ion moment 10.65 muB; saturation 10 muB | 10.646; 10.0 | 4/3 x sqrt(7.5 x 8.5); 4/3 x 7.5 | yes |
| B-01 | rho(30 K)/rho(300 K) = 1.8 | 8.4/4.55 = 1.85 | read from Fig. 2(a) | yes |
| B-05 | 17 S for alpha = 10^6; alpha about 3.4e7 per m | 17.5 S; 3.43e7 | e^2/(2 pi^2 hbar) = 1.233e-5 S; x = hbar/(4 e L^2 B) = 0.0411 at L = 100 nm, B = 0.4 T; bracket psi(0.5 + x) - ln x = 1.417; 600/(1.233e-5 x 1.417) | yes |
| B-06 | mu B = 1 at 2.2-2.6 T | 2.19 T; 2.58 T | 1/0.4571 and 1/0.3873 (m2/Vs) | yes |
| B-09 | sigma_xx(0) = 1.54e5 S/m, rho(0) = 0.65 mOhm cm | 1.536e5 S/m; 0.651 mOhm cm | e x (1.3e24 x 0.0691 + 1.16e24 x 0.3873 + 9.18e23 x 0.4571) | yes |
| B-09 | rho_xx(9 T) = 4.0 mOhm cm; MR +520 % | 4.03; +519 % | classical three-band conductivity tensor with the same parameters, holes positive, electron negative, inverted to resistivity | yes |
| B-09 | ratio of fitted to measured rho(0): 6.6 | 4.3/0.651 = 6.6 | | yes |
| B-12, B-08 | n = 1.3e18 cm^-3 from the 9 T Hall slope | 1.34e18 | 9/(1.602e-19 x 4.2e-5) m^-3 | yes |
| D-02 | 29 and 34.5 meV = 234 and 278 cm^-1 | 234; 278.3 | x 8.0655 | yes |
| D-07 | sigma_dc = 135 S/cm | 135.2 | omega_p = 0.18 eV/hbar = 2.73e14 rad/s; omega_p^2 eps0 = 6.62e17; gamma = 260 x 2 pi c = 4.9e13 | yes |
| D-07 | ratios 1.27 (optical) and 1.85 (transport); 26 % at 300 K | 0.162/0.128 = 1.27; 0.220/0.119 = 1.85; (0.220 - 0.162)/0.220 = 26 % | read from Fig. 5(a) | yes |
| D-08 | gamma +70 %; omega_p^2 +44 % | 260/150 = 1.73; (180/150)^2 = 1.44 | | yes |
| D-09 | eps_inf = 27; GdPtBi screened 30-36 cm^-1; ratios 4.8 and 23 | 27.2 and 26.8; 300/sqrt(100) = 30, 300/sqrt(70) = 36; 1452/300 = 4.84; 4.84^2 = 23.4 | | yes |
| D-06 | E_F about 74 meV, 2 E_F about 1200 cm^-1, m* about 0.066 m_e | 73.7 meV; 1189 cm^-1; 0.0655 | m* = n e^2/(eps0 omega_p^2) with n = 1.54e24 m^-3, omega_p = 0.18 eV/hbar; E_F = hbar^2 (3 pi^2 n)^(2/3)/(2 m*) | yes (assumption-dependent; stated) |

## 3. Quotations

All 56 claim texts were compared with `paper.txt` programmatically (case-folded, whitespace, ligature and dash normalized, ellipses split). 46 matched exactly as continuous strings. Ten did not match as a continuous string only because the PDF text extraction interrupts them with a page number, a figure caption or a column break, or reorders superscripts (A-04, B-02, B-04, D-01, D-02, D-03, D-07, D-11, F-01, F-02). Each was checked by locating the point of divergence in the extracted text and reading the continuation: in every case the claim words continue correctly in the paper. Locations were checked against the page images for the quoted passages. Quotes from sources (C-001 to C-007) were compared with the fetched text; C-001 and C-006 are trimmed with ellipses. No claim text was found to be non-verbatim.

## 4. Consistency

Verdict, severity and confidence were generated from one data set for `claims.json`, the scrutiny files and Appendix A of the synthesis, and compared after generation: no difference found. The validator's headline rule (headline claims judged Unsupported or Contradicted must be Critical; Partially Supported must be Major) was met by judging on the merits: C-03 (both components) was kept non-headline and judged for the two-fold component only (it is Contradicted, Major), with the four-fold part judged separately as the headline C-04 (Partially Supported, Major); F-03 and F-05 were judged Partially Supported, not Unsupported, because the narrower statement that a field-dependent change of the magnetotransport near 3-4 T exists and is consistent with the data stands. These decisions were made before the validator was run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| M1 (C-03, C-02, C-04) | The abstract's 'sign' means a phase change of both components, the text says 'indicating a change in the phase', and the fits are 'reasonable'. | yes: Fig. S4(c) shows C2 with one sign at every field; the fits visibly miss 7 and 9 T at 2 K; the review keeps C4 as Partially Supported | none |
| M2 (B-08, B-09, B-10) | The model fits sigma_xy, the paper says it is 'best described' by three bands; carrier parameters and mobilities depend on field and magnetic state, so zero-field resistivity need not match. | yes: the fit assumes field-independent parameters; the mismatch is a factor 6.6 in zero-field and the MR sign is opposite; the review keeps the nonlinear Hall data as compatible with several carrier types | verdict kept (Partially Supported) |
| M3 (B-06, C-07, F-03, F-05) | The wording is hedged ('suggests', 'likely'); the paper lists three mechanisms and says the calculations do not follow the Fermi surface; the heat capacity shows the AFM state is suppressed above about 3 T, i.e. a spin-polarized regime above it. | yes: AFM suppression is not saturation (M = 4.8 muB at 4 T of about 10 muB), the same scale appears at 4 K above T_N, the orbital MR is not modelled; the review rates these Partially Supported (Major), not Critical, and recognizes that the 3-4 T scale is a real finding | none |
| M4 (D-06, D-09) | D-11 hedges ('cannot be excluded'), and the review's E_F estimate rests on assumptions (single parabolic band). | yes: the quoted 'suggests that DyPtSb lacks the three-fold band crossings' is unhedged; even if the E_F estimate is off by a factor of two, the Drude weight is five times that of GdPtBi and [46] states the nodes must lie within the window | verdict kept (Unsupported, Major, Medium) |
| M5 (E-01, E-06) | The authors present the sensitivity to functional and lattice parameter themselves and state the limits of the calculation; they say 'can account for' and 'possible explanation'. | yes: the review credits the displayed sensitivity (E-03, E-05 Supported) and rates E-01 Partially Supported; E-06 stays Unsupported only for the link to the AMR, which no calculation provides | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Synthesis said 'Eight references were opened' with a failed attempt listed among them | 'Seven references were opened; an attempt on [16] failed' | 06_synthesis.md | none | no |
| 2 | C-006 reference gave first author as 'S. Feng' | 'W. Feng, D. Xiao, Y. Zhang and Y. Yao' (matches the record) | citations.json | none | no |
| 3 | Ref_60 and ref_36 stated full-text access although only the abstract and targeted passages were read | access lowered to abstract in the deep-dive files and in citations.json | 04_references/ref_60.md, ref_36.md, citations.json | D-10, D-11, D-01 (verdicts unchanged) | no |
| 4 | Extraction headline list (Phase 0) flagged 'semiconductor-like' and the inference 'lacks three-fold crossings' as headline, while the registry flags differ | headline list in 00_extraction.md rewritten to match the registry | 00_extraction.md | B-01, D-06, E-06 (flags only) | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error: C-008 to C-010 are unverified, not erroneous, and the statements that lean on them are marked as such (E-02, F-02) or are not relied on (C-009, C-010).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 ([16], Al-Sawai et al.): E-02 (LuPtSb band order; Cannot Evaluate) and F-02 (Sb versus Bi trend; Supported, Low); C-009 ([53]) and C-010 ([54]) listed but no statement of the review depends on them. Many of the paper's own references ([43], [44], [25], [33], [64], [6], [29], [17], [19], [30]) were record-checked only and not read; they appear in no citation entry of the review.
