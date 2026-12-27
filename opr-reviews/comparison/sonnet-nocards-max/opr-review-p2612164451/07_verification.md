# Verification log

Done in a fresh context: no (single agent, no sub-agent tool)
Web access: yes

**Interruption and resumption.** The run was interrupted by a usage limit and, separately, by a context compaction. It was resumed on the coordinator's message ("The usage limit has reset: continue your review from where you stopped. Re-read your own output and work folders to see what is done, keep to the same brief and isolation rules, and note the interruption in 07_verification.md") from the files on disk, under the same brief and the same isolation rules. Nothing was carried over from memory alone: the first draft of `05_methods.md` that was written from a compressed summary after the compaction contained errors, which the re-reading of the registry, the scrutiny files and the paper exposed, and it was rewritten (item 11 in section 6). Every check below was run on the files and on scripts kept in the work folder (`calc/verify_numbers.py`, `calc/consistency.py`, `calc/cite_use.py`, `calc/summ_check.py`, `calc/locate.py`, `calc/check_all_quotes.py`, `calc/check_all_quotes_short.py`, `build/check_quotes.py`, `build/check_cites.py`, `build/check_refquotes.py`, `build/check_outputs.py`) and with the skill's `scripts/verify_citations.py`.

## 1. Sources

All 26 entries of `citations.json` were collected from phases 1 to 6 (every `[n]` source used as evidence in a Literature or Check paragraph has a citation id, and the claims listed in `used_for` of each citation are exactly the claim blocks that mention its id: 0 differences). No source was found to be in error; the two that could not be opened are listed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | J. E. Dill et al., Erratum to the paper's ref [61] (J. Appl. Phys. 139, 2026), doi:10.1063/5.0329983 | metadata only (the record exists; the journal page refused the request) | could not open | none (content unread) | Keep as unverified. It is mentioned only as a caveat on C-011 (in the reference table of `01`, in `04_references/ref_61.md` and in Section 6 and Appendix B of the synthesis); no claim block uses it, and no Contradicted verdict or Critical severity rests on it (the Critical verdict of D-06 rests on the paper's own numbers, C-001 and C-011) |
| C-024 | Z. Ali et al., Theoretical studies of the paramagnetic perovskites MTaO3 (M = Ca, Sr and Ba), Mater. Chem. Phys. 162, 308 (2015), doi:10.1016/j.matchemphys.2015.05.072 (the paper's ref [33], the source of the bulk lattice parameter 4.007 angstrom) | metadata only (the publisher page could not be opened) | could not open | none (content unread) | Keep as unverified. A-02 stays Partially Supported, Minor, Medium and says that the lattice parameter was not verified here; no Critical or Contradicted statement rests on it |

Valid: C-001 to C-011, C-013 to C-023, C-025 and C-026 (24 sources: 10 read in full, 14 at abstract level; the access level of each is in `citations.json`).

Record check. The skill's `verify_citations.py` was run on `citations.json`: 26 of 26 records agree with Crossref or arXiv on first author, year and title. It first reported six mismatches (C-003, C-005, C-007, C-010, C-011, C-012), which were faults of the registry entries and not of the sources (item 29 in section 6). Five titles (C-003, C-013, C-014, C-016, C-023) contain mark-up in the registry record and were compared with the reference text by hand: they agree. For the paper's own list of 65 references, the same script matched 62; [2] was not found by its DOI (a bibliographic search finds a record that matches the reference as cited) and [39] and [40] carry no identifier and were not checked.

Support check. For each of the 24 valid sources, the supporting quotation stored in `citations.json` (at most 40 words) was compared with the stored text of the source (full text, or the abstract for the 14 abstract-level sources): 21 match directly, C-010 matches in fragments (the text extraction splits its subscripts), and C-008 and C-011 match only after the two-column interleaving of the text extraction is undone, which was done by hand against the left and right columns. The numbers that the review attaches to [28] (8e-9 ohm cm, RRR near 1e4, 1000 % at 1 to 2 T, nearly 40 000 % at 9 T, 1e-4 ohm cm for STA on GdScO3, mobilities of 5 000 to 10 000) were re-read in its text during this phase and agree.

## 2. Numbers

Every figure that the review derived was recomputed from the inputs read from the paper and its figures (inputs are named in the calculation column; figure readings are approximate). The script is `calc/verify_numbers.py`.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | -2.55 % (paper: about -2.5 %) | -2.546 % | (3.905 - 4.007)/4.007 | yes |
| A-02 | -1.7 % with the LDA value 3.971 | -1.66 % | (3.905 - 3.971)/3.971 | yes |
| A-02 | relaxed constant near 3.98 A, strain near -1.9 % | a0 = 3.982 A; eps = -1.87 %; vs 4.007: -1.94 % | c/a = (1 - k eps)/(1 + eps), k = 2 nu/(1 - nu), nu = 0.3, inputs a = 3.908, c = 4.046 | yes (strain of the film relative to a0) |
| A-01 | in-plane constant within 0.1 % of 3.905 | 0.077 % | (3.908 - 3.905)/3.905 | yes |
| A-06 | coherence length 3 to 4 nm for a 2.5 degree width | 3.4 nm (2theta = 44.8 deg) | L = 0.9 lambda/(beta cos theta), lambda = 1.5406 A, d(002) = c/2, c = 4.04 | yes |
| A-06 | about 0.2 degrees expected for a coherent 41 nm film | 0.21 deg | beta = 0.9 lambda/(L cos theta), L = 41.2 nm | yes |
| A-07 | c falls by 0.3 % (4.025 to 4.012 A) | 0.32 % | (4.025 - 4.012)/4.025 | yes |
| A-03 | spread of c across thickness 0.4 % (4.025 to 4.040) | 0.37 % | (4.040 - 4.025)/mean | yes |
| D-02, A-10 | n_theory = 1.55e22 cm-3 | 1.554e+22 cm-3 | 1/(4.007e-8 cm)^3 | yes |
| D-02, A-10 (C-024 sensitivity) | n_theory depends on a = 4.007 A from [33]; with the LDA value 3.971 A the comparisons do not change | n_theory = 1.60e+22 cm-3; 2e21 is 12.5 % of it; 10.7 % gives 1.71e+21, 15 % below 2e21 | 1/(3.971e-8 cm)^3, then 2e21/n and 0.107 n | yes (13 %, within 20 %: unchanged) |
| D-02 | 13 % of n_theory for 2e21 | 12.9 % | 2e21/1.554e22 | yes |
| A-10, D-02 | 10.7 % Ta4+ gives 1.7e21, within 20 % of 2e21 | 1.66e+21 cm-3; 17 % below 2e21 | 0.107 x 1.554e22 | yes |
| A-11 | Ta4+ fraction changes by a factor 1.35 (3e-4 to 3e-5 torr) | 1.35 | 10.7/7.9 | yes |
| A-11, B-02 | rho(300 K) falls by 2.6 orders (3e-4 to 3e-5 torr) | 2.59 orders | log10(1.0e-1/2.6e-4), values read from Fig. 3(a) | yes (reading) |
| A-11, B-02 | rho(2 K) falls by 4.7 orders | 4.68 orders | log10[(1.0e-1/31)/(2.6e-4/3897)] | yes (reading) |
| B-05 | sheet resistance at 300 K: 319, 92, 63, 63, 87, 65 ohm | 319, 92, 63, 63, 87, 65 | rho(300 K)/t, values read from Fig. 3(d) | yes |
| B-05, B-06 | sheet resistance at 2 K: 0.027 to 0.047 ohm for t of 11.4 nm and above | 0.083, 0.028, 0.038, 0.027, 0.047, 0.027 | rho(300 K)/RRR/t | yes (0.027 to 0.047 for the last five; 8.3 nm: 0.08) |
| B-01 | rho(2 K) 3.2 to 3.6 orders below rho(300 K) | 3.22 to 3.59 orders | log10(RRR), RRR 1650 to 3850 read from Fig. 3(d) | yes |
| B-08, B-09 | crossover A/B: 1036, 18, 19, 17, 786, 1507 K (Table S1) | 1036, 18, 19, 17, 786, 1507 | A/B per row of Table S1 | yes |
| B-09 | 100 K with the main-text A and B | 100 K | 5.54e-6/5.54e-8 | yes |
| B-08 | rho(250 K) from Table S1: 67, 88, 129 (matching plots) and 8.9, 9.3, 15.5 | 8.3 nm: 8.9, 11.4 nm: 67.1, 22.3 nm: 88.1, 32.5 nm: 128.6, 44.6 nm: 9.2, 56.8 nm: 15.5 | rho0 + A T^2 + B T^3 at 250 K (uOhm cm) | yes (plots in Fig. S7: about 172, 67, 88, 130, 228, 235) |
| B-08 | main-text values give about 1.3 uOhm cm at 250 K | 1.31 | 0.102 + 5.54e-6 x 250^2 + 5.54e-8 x 250^3 | yes (about 130 times below the plotted 170 to 235) |
| B-08 | main-text A is 13 to 38 times below any row | 12.8 to 38.1 | row A/5.54e-6 (rows: 0.71e-4 to 2.11e-4) | yes (the smallest row A is 0.71e-4, the review's 0.7e-4) |
| B-08 | [41]: A of order 3e-4 uOhm cm K-2 (28/300^2), 56 times the main text A | 3.1e-04; ratio 56 | rho(300 K)/300^2 = 28/90000 (order-of-magnitude estimate), then /5.54e-6 | yes (corrected from 'about 50 times' in Phase 7) |
| C-02 | ratios 6.9, 6.6 and 3.6 (not ten) | 6.9, 6.6, 3.6 | 1225/177, 1225/185, 1225/340 | yes |
| C-04 | earlier values 30 to 800 times larger | 33 to 847 | 4e4/1225 and 1.5e5/177 | yes |
| C-01 | earlier values 30 to 120 times larger than 1225 % | 33 to 122 | 4e4/1225 and 1.5e5/1225 | yes (corrected from '30 to 100' in Phase 7) |
| C-01 | (mu B)^2 of about 13 for mu = 4000 cm2/Vs at 9 T | 13.0 | (0.4 m2/Vs x 9 T)^2 | yes (corrected from 12 in Phase 7) |
| D-02 | the 32.5 nm film is about three times lower in n than the 11.4 nm film | 2.8 and 2.8 | 1.95e21/0.7e21 and 2.4e21/0.85e21 | yes |
| D-02, B-06 | n x t is 2.2 to 2.8e15 cm-2 for both films | 11.4 nm: 2.22 to 2.74 e15; 32.5 nm: 2.27 to 2.76 e15 | n x t, n read from Fig. S9(c) | yes |
| D-03, D-06 | single-band mobility 25 cm2/Vs at 300 K | 24.8 cm2/Vs | 1/(e n rho), n = 2.4e21 cm-3, rho = 1.05e-4 ohm cm | yes |
| D-03 | film sheet conductance at 300 K 1.1e-2 S | 1.09e-02 S | e n t mu | yes |
| D-04 | apparent single-band density 7.5e14 cm-2 from R_xy = 7.5 ohm at 9 T | 7.49e+14 cm-2 | B/(e |R_xy|) | yes |
| D-04 | against 2.2 to 2.7e15 cm-2 at 100 to 300 K (R_xy at 9 T: 2.5 ohm at 100 and 200 K, 2.05 ohm at 300 K, Fig. 6(b)) | 2.25e+15 and 2.74e+15 cm-2 | B/(e |R_xy|) | yes (corrected from 'at 300 K' in Phase 7) |
| D-06, E-02, D-09 | measured sheet conductance of the 11.4 nm film at 2 K about 32 S (from rho0 of Table S1) | 32.3 S (R_sq = 0.0310 ohm) | t/rho0, rho0 = 3.53e-8 ohm cm (Table S1), t = 11.4 nm | yes (the draft said 32.6 S, which used rho0 = 3.5e-8; corrected to 'about 32 S' in Phase 7) |
| F-07, D-09 | 36 S for the 32.5 nm film | 36.2 S | t/rho0, rho0 = 8.98e-8 ohm cm (Table S1) | yes |
| D-06 | film 8.9e-3, 2DEG 1.6e-2, substrate 0.08, sum 0.10 S | 8.90e-03, 1.56e-02, 8.01e-02; sum 0.105 S | e n t mu per channel (n = 1.95e21 and mu = 25 for the film; 3.2e13 cm-2 and 3050 for the 2DEG; 1e16 cm-3, 0.5 mm and 1000 for the substrate) | yes |
| D-06 | measured 32.6 S is a factor 310 above the model | 309 | 32.6/0.1045 | yes |
| D-06 | model magnetoresistance at 9 T of 35 % (measured 1220 %) | 35 % | three-channel Drude model, same inputs | yes |
| D-06 | mobility at 2 K at constant density about 8e4 cm2/Vs, 3250 times the fixed 25 | 8.1e+04 cm2/Vs (25 x 3250); 7.4e+04 to 9.1e+04 from 1/(e n rho0) with n = 2.4e21 and 1.95e21 | mu(2 K) = mu(300 K) x rho(300 K)/rho(2 K), RRR = 3250 from Fig. 3(d) | yes (corrected from 9e4 and 3700 in Phase 7) |
| D-09, F-07 | 2DEG carries 0.05 % and 0.03 % of the measured conductance | 0.048 % and 0.034 % | G_2DEG/G_measured, n = 0.32e14 and 0.26e14 cm-2, mu = 3050 and 2920 | yes |
| D-08 | n_2DEG at 20 K is 3.0 (11.4 nm) and 4.4 (32.5 nm) times its value at 2 K | 3.0 and 4.4 | ratios of the Fig. 6(d) readings | yes (corrected from 'a factor of 3 to 4' in Phase 7) |
| D-11 | mobility of [31] exceeds 10 000, more than three times 3050 | 3.3 times | 10000/3050 | yes |
| E-02 | e^2/(pi h) = 1.2e-5 S | 1.2331e-05 S | e^2/(pi h) | yes |
| E-02 | relative change of about 4e-7 for 32.6 S | 3.8e-07 | 1.233e-5/32.6 | yes |
| E-03 | alpha = 9e5 | 9.04e+05 (e^2/(pi h t) = 5.53e-04 S/um) | alpha = d_sigma/(e^2/(pi h t)), d_sigma = 500 S/um at 5 T (22.3 nm film) | yes |
| E-03 | alpha = 2.5e6 | 2.54e+06 (e^2/(pi h t) = 1.08e-03 S/um) | alpha = d_sigma/(e^2/(pi h t)), d_sigma = 2750 S/um at 5 T (11.4 nm film) | yes |
| E-03 | change is 45 % of the zero-field conductivity (22.3 nm) | 45 % (sigma0 = 1114 S/um from rho0 = 8.98e-8 ohm cm) | 500/sigma0 | yes |
| E-03 | about 90 % for the 11.4 nm film | 97 % with rho0 = 3.53e-8; 88 % with 3.2e-8 ohm cm | 2750/sigma0 | yes within reading uncertainty (88 to 97 %) |
| E-03 | at most about 55 cells if each cell layer were a channel (alpha <= 55) | 56 cells | 22.3 nm/4.007 A | yes |
| E-02 | l_e 285 nm for the fitted 2DEG (11.4 nm) | 285 nm; B_e = 2.0 mT | l_e = hbar k_F mu/e, k_F = sqrt(2 pi n); B_e = hbar/(4 e l_e^2) | yes (B_e 2 to 3 mT) |
| E-02 | l_e 246 nm (stated 250) for the fitted 2DEG (32.5 nm) | 246 nm; B_e = 2.7 mT | l_e = hbar k_F mu/e, k_F = sqrt(2 pi n); B_e = hbar/(4 e l_e^2) | yes (B_e 2 to 3 mT) |
| E-02 | film mean free path 4 to 23 um | 22.7 um (rho0 = 0.035 uOhm cm) | l = hbar k_F/(n e^2 rho0), k_F = (3 pi^2 n)^(1/3), n = 2e21 cm-3 | yes |
| E-02 | film mean free path 4 to 23 um | 4.3 um (rho0 = 0.185 uOhm cm) | l = hbar k_F/(n e^2 rho0), k_F = (3 pi^2 n)^(1/3), n = 2e21 cm-3 | yes |
| E-08 | l_phi at 50 K (11.4 nm) from B_phi = 1.85 T | 9.4 nm | l = sqrt(hbar/(4 e B_phi)), B_phi read from Fig. 5(b) | yes (stated 11, 6.6, 8.5, 9.7; the 11.4 nm value is read from the plotted fit) |
| E-08 | l_phi at 50 K (22.3 nm) from B_phi = 3.80 T | 6.6 nm | l = sqrt(hbar/(4 e B_phi)), B_phi read from Fig. 5(b) | yes (stated 11, 6.6, 8.5, 9.7; the 11.4 nm value is read from the plotted fit) |
| E-08 | l_phi at 50 K (32.5 nm) from B_phi = 2.25 T | 8.6 nm | l = sqrt(hbar/(4 e B_phi)), B_phi read from Fig. 5(b) | yes (stated 11, 6.6, 8.5, 9.7; the 11.4 nm value is read from the plotted fit) |
| E-08 | l_phi at 50 K (41.2 nm) from B_phi = 1.80 T | 9.6 nm | l = sqrt(hbar/(4 e B_phi)), B_phi read from Fig. 5(b) | yes (stated 11, 6.6, 8.5, 9.7; the 11.4 nm value is read from the plotted fit) |
| E-10 | fitted l_phi(T) curves fall by factors 3.4 to 4.1 from 10 to 50 K (about 34 to 9.5, 37 to 11 and 33 to 8 nm, read from Fig. 5(e)) | 3.6, 3.4, 4.1; exponents 0.79, 0.75, 0.88 | factor = l(10 K)/l(50 K); exponent = ln(factor)/ln(50/10) | yes (0.75 to 0.88, 'about 0.75 to 0.9') |
| E-10 | T^-0.5 gives a factor 2.2 (about 15 nm at 50 K from 34 nm) | 2.24; 15.2 nm | 5^0.5 | yes |
| E-11 | B_phi rises 10 to 24 times from 10 to 50 K | 11.4 nm: 10.1, 22.3 nm: 23.5, 32.5 nm: 11.6, 41.2 nm: 12.3 | (l_phi(10 K)/l_phi(50 K))^2 with l_phi from Fig. 5(e) (B_phi is proportional to 1/l_phi^2) | yes (10 to 24) |
| A-06 | rocking curve six times narrower than the best of [30] (about 0.5 degrees) | 6.25 | 0.5/0.08 | yes |
| F-01, F-02 | hbar^2/(2 m0) = 3.81e-20 eV m^2 | 3.810e-20 | hbar^2/(2 m0)/e | yes |
| F-01, F-02 | m times l_SO = 31.75 nm m0 for 1.2e-12 eV m | 31.75 nm | 3.81e-20/1.2e-12 | yes |
| F-01, F-02 | about 2.8 m0 for l = 11.5 nm | 2.76 m0 | 31.75 nm/11.5 nm | yes |
| F-01, F-02 | 3.3e-12 eV m for m0 and 11.5 nm | 3.31e-12 eV m | 3.81e-20/11.5e-9 | yes |
| F-02 | 1.1 to 3.4e-12 eV m for l_so 4.0 to 12.1 nm at 2.8 m0 | 1.12e-12 to 3.40e-12 | 3.81e-20/(2.8 l) | yes |
| F-02, F-06 | splitting 2 alpha k_F about 3 meV (2DEG) and 9 meV (film) | 3.4 meV and 9.4 meV | 2 alpha k_F, alpha = 1.2e-12 eV m, k_F = sqrt(2 pi n) and (3 pi^2 n)^(1/3) | yes |
| F-05 | STA below four systems by factors 1.7 to 10 | 1.7 to 10.0 | Fig. 5(d) readings: LAO/STO 2e-3, CaZrO3/STO 1.2e-2, STA 1.2e-3 eV nm | yes |
| F-05 | [49] 12 to 15e-12 eV m is 10 to 12 times 1.2e-12 | 10.0 to 12.5 | 12/1.2 and 15/1.2 | yes (10 to 12.5; the review's 'to 12' truncates 12.5) |
| F-04 | 1.2e-12 is about 20 % above 1.0e-12; the maximum of [30] is 40 % higher | 20 % and 42 % | 1.2/1.0 - 1 and 1.7/1.2 - 1 | yes |
| F-07 | sheet change at 5 T of 31 S against 0.016 S, a ratio of 1500 to 2000 (11.4 nm) | 2005 | (d_sigma x t)/G_2DEG; d_sigma x t = 31.4 S | yes |
| F-07 | sheet change at 5 T of 19 S against 0.012 S, a ratio of 1500 to 2000 (32.5 nm) | 1550 | (d_sigma x t)/G_2DEG; d_sigma x t = 18.9 S | yes |
| F-07 | 22.3 nm film: sheet change 11 S | 11.2 S | 500 S/um x 0.0223 um | yes |

All 74 recomputations agree with the review within the stated rounding, after seven statements were corrected because the recomputation had shown them to be inexact (items 14, 15, 16, 18, 19, 20 and 22 in section 6). The lattice-parameter sensitivity row shows that the unverified source C-024 does not change the conclusions drawn from the one-electron-per-cell density.

## 3. Quotations

- **Claim texts.** All 62 claim texts were compared with the paper text (normalised for hyphens, ligatures and spaces; claims with ellipses segment by segment): 62 verbatim, 0 differences. The five quotations that had differed in earlier drafts are item 1 in section 6.
- **Location.** The page on which each claim text appears was compared with the location given for the claim. The seven claims whose first quotation lies in the Abstract (C-01, D-09, E-02, F-02, F-06, G-04, G-05) give the Abstract as one of their locations and need no page for it. Eight claims were located one page off and were corrected: B-02, B-03 and B-04 (p. 5 to p. 4) and C-01 (its main-text sentence), C-02, C-03, C-04 and C-05 (p. 6 to p. 7). Figure and table pages quoted in Basis lines were compared with the page of each caption (Fig. 1 p. 3, Fig. 2 p. 5, Fig. 3 p. 6, Fig. 4 p. 7, Fig. 5 p. 9, Fig. 6 p. 11, Figs. S1 to S9 pp. 15 to 24, Table S1 p. 22): one ambiguous Basis line (D-03) was reworded.
- **Quotations in the review files.** All 267 double-quoted strings in `01_checklist_and_references.md`, `02_claims_registry.md`, `03_scrutiny/`, `04_references/`, `05_methods.md` and `06_synthesis.md` were compared with the text of the paper and of the sources (full text or abstract). 265 match; the two that do not match literally are the quotations of C-008 and C-011, which were verified by hand against the two columns of their pages (the text extraction interleaves the columns). In an earlier pass of this phase, quotation marks around paraphrases and around words that are not in the paper were found in `01`, group A, group D, group F, group G, `05` and `06`; they were made verbatim or removed (item 13). The other match script reports three further unmatched strings (in group B, group D and group G); each is the text between the closing mark of one quotation and the opening mark of the next, not a quotation.
- **Reference files.** 54 quotations in the 18 files of `04_references/` were compared: 51 match; [57] and [61] are the two interleaved quotations above, and the quotation 'not well known' in the table of ref_28 is a quotation of the source [28] (found in its text, "the bulk lattice parameter of SrTaO3 is not well known"), which the script reads as a quotation of the paper.

## 4. Consistency

For each of the 62 claims the verdict, severity, confidence and tier were compared between its scrutiny block, the Appendix A table of `06_synthesis.md` and `claims.json`: 0 differences. Totals: Supported 9, Partially Supported 30, Unsupported 15, Contradicted 8, Cannot Evaluate 0; Critical 9, Major 5, Minor 37, Cosmetic 2, no severity 9 (the Supported claims); High confidence 27, Medium 35, Low 0; tier 1 for 42 claims and tier 2 for 20 claims. The rubric rules hold: severity is empty exactly for Supported claims; all headline claims that are Unsupported or Contradicted are Critical (D-09, E-02, F-02, F-05, F-06, F-07, G-04), and the headline claim C-01 is Supported. Every basis and `blocked_by` id exists. No Critical severity or Contradicted verdict has an unverified source in its basis (C-012 and C-024 appear in none of them). The short `summary` lines of `claims.json` were compared figure by figure with their blocks; six were brought into line (item 24). The text of `06_synthesis.md` carries no verdict tally; its Appendix A table is generated from the same data as `claims.json`. In this phase one verdict changed on the merits (D-03, item 26).

## 5. Defence pass

The strongest reply the authors could make from the paper itself, for each of the 9 Critical and 5 Major findings.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-06 | Fixing three of the six parameters is what [28] did; the fixed values are measured ones (film density and mobility from the Hall data, substrate mobility from the literature); the fit follows R_xy at all temperatures from 2 to 20 K with smooth parameter trends | yes, in D-06 (1) to (3): three free parameters for one smooth curve; the fixed film mobility is the 300 K value and is 3250 times below what the film's own resistivity implies at 2 K; the channels give 0.10 S against about 32 S measured (a factor 310) and 35 % against 1220 % magnetoresistance; [28] fixed its parameters with independent measurements on insulating GdScO3, this paper has none | none; verdict stays (Unsupported, Critical, High) |
| D-09 | Two films of different thickness (11.4 and 32.5 nm) give the same 2DEG mobility (3050 and 2920 cm2 V-1 s-1) and similar density, and a hole-like interfacial channel is predicted by band alignment [28]; a thickness-independent channel points to the interface | partly: the block said there was no thickness dependence, which overlooked the two films. Now answered with evidence: the two-film similarity fits a thickness-independent channel at the interface, inside the film or in the substrate alike; the hole-like sign is an input (Eq. 4); the fitted 2DEG carries 0.03 to 0.05 % of the measured conductance; the 32.5 nm R_xy data are not shown | answered with evidence (item 25); verdict stays (Unsupported, Critical, Medium) |
| E-02 | The low-field cusp is the standard weak-antilocalization signature; the HLN expression is routinely fitted over several tesla at oxide interfaces ([56] to 4 T), and the two-dimensional form holds as l_phi (30 to 35 nm) is of the order of the thickness | yes, in E-02 (1) to (4) and Literature: the correction is of order e2/(pi h) = 1.2e-5 S per channel (relative size 4e-7 for 32 S) against a cusp of tens of percent; with the paper's own l_e of 250 to 285 nm the characteristic field B_e is 2 to 3 mT while the fit runs to 5 T; [56] checked the regime where l_e is a few nanometres and [57] quotes B_e near 100 T; l_phi falls below the thickness of the 22.3 nm film above about 15 K | none |
| E-03 | A large prefactor is expected for a thick conductor with many parallel channels, as the paper says | yes, in E-03: alpha is 9e5 (22.3 nm) and 2.5e6 (11.4 nm); a 22 nm film has about 55 unit cells, so even independent cell layers could not exceed about 55; the fitted change is 45 to 90 % of the whole conductivity (classical size); no source for "commonly observed"; [56] and [30] fix the prefactor at order one | none |
| F-02 | 1.2e-12 eV m follows from the standard relation and agrees in order with [30] (STA on LSAT) and [59] (SrNbO3 on LSAT) | yes, in F-02 Literature and Internal evidence: the order of magnitude agrees, but the mass is not stated (2.8 m0 is needed, the free-electron mass gives 3.3e-12), the range over the plotted l_so is 1.1 to 3.4e-12, and the input B_SO comes from a fit that fails E-02 and E-03 | none |
| F-05 | "One of the largest" is relative to the twelve systems of Fig. 5(d), which include non-oxide interfaces and films; STA is within a factor of ten of the top and above the SrNbO3 and SrIrO3 films | yes, in F-05: the figure shows STA fifth of seven oxide systems, 1.7 to 10 times below four oxide-interface systems (recomputed in section 2); the claim says "among oxide interfaces to date"; the sources the paper cites ([49], [59], [30]) place 1e-12 eV m among, not above, oxide-interface values; the reading "among metallic oxide films" is discussed in Alternatives; a log axis makes the factor-of-ten ranking robust to reading error | none; verdict stays (Contradicted, Critical, High); both sources in its basis, C-015 and C-007, are verified |
| F-06 | "Observation of giant Rashba spin splitting" is the usual shorthand in transport papers for a Rashba coefficient derived from weak antilocalization | yes, in F-06 Strongest reading and Literature: no measurement in the paper resolves a spin splitting, the splitting 2 alpha k_F (3 to 9 meV) is never given, and the benchmark studies add gate tuning and a mechanism test that the paper lacks | none |
| F-07 | A quantum correction can come from a minority phase-coherent channel (the 2DEG) on top of a large classical background, so the share of the current is irrelevant | yes, in F-07 (1) and Literature: the fitted change at 5 T is 31 S (11.4 nm) and 19 S (32.5 nm) against 0.016 S and 0.012 S for the whole 2DEG (a ratio of 1500 to 2000, recomputed in section 2), and a true correction is about 1e-5 S per channel (E-02); [30] finds the same order on insulating LSAT | none |
| G-04 | The platform statement summarises a very low resistivity (RRR 3897), a magnetoresistance of 1200 %, a mobility near 3000 and a Rashba coupling of the order of other oxide interfaces | yes, in G-04: the high-mobility part rests on D-09, the strong-coupling part on F-02, F-05 (fifth of seven) and F-07, and no device-relevant quantity is measured (G-03); "establish" is the paper's word | none |
| B-06 | The thickness trend of the resistivity and the constant n times t show a thickness-independent channel (interface or substrate) in parallel with the film, as the paper says | yes, in B-06 Alternatives: the non-uniform conduction is accepted (the verdict is already Partially Supported) but a vertical oxygen gradient, thickness-dependent film quality, a conducting STO surface and growth-to-growth variation are not excluded | none |
| D-04 | The non-linear Hall response proves coexisting hole-like and electron-like carriers | yes, in D-04: the review accepts that a component of opposite sign (or a band of negative curvature) is needed, recomputed from Fig. 6(a) (apparent density 7.5e14 cm-2 against 2.2 to 2.7e15 at 100 to 300 K); what is not shown is that they are separate spatial channels ([28] assigns the same effect to Fermi-surface curvature without hole pockets) | none; wording of the 300 K density made exact (item 21) |
| D-11 | [31] reports mobilities above 10 000 at low temperature for particular LAO/STO samples; typical LAO/STO mobilities are hundreds to a few thousand, so against a conventional 2DEG the ratio is large | yes, in D-11 Alternatives: typical values may support a smaller ratio, but the claim cites [31], whose abstract says "exceeding 10,000 cm2 V-1 s-1" (more than three times 3050), and [14] reports 100 000 for SrNbO3; confidence is Medium because only the abstracts were read and they do not give the temperature or density | none; Medium confidence already carries this |
| E-04 | The four-parameter expression visibly follows all curves below 50 K and is the standard analysis | yes, in E-04: the review agrees that it follows the plotted curves, and says that smooth monotonic curves are fitted by four parameters, that the sub-0.5 T window is a few percent of the axis, and that no residuals or uncertainties are given | none; verdict stays Partially Supported |
| F-01 | alpha_R = hbar^2/(2 m l_SO) is the standard relation, used in [30] and [59] | yes, in F-01: the relation is accepted as legitimate for a Dyakonov-Perel-limited 2D system; the mass is unstated, the mechanism untested and the length comes from an invalid fit (E-03), so the conversion is formal only | none |

No reply exposed a verdict that had to be lowered. One reply (D-09) exposed an inexact sentence in the block, which was corrected (item 25).

## 6. Corrections made

Items 1 to 10 were made earlier in the run, when the claims, scrutiny blocks and reference files were built; items 11 and 12 in phases 5 and 6, after the interruption; items 13 to 29 in this phase.

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Five claim quotations differed from the paper text (found by the comparison script) | Replaced by the verbatim text | 02, 03_scrutiny | five claim blocks (not logged individually) | no |
| 2 | F-04 was first judged Contradicted, which was too strong: 1.2e-12 eV m is about 20 % above SrNbO3 (1.0e-12, called comparable by the paper) and inside the 0.88 to 1.7e-12 range of [30], so "exceeds" is true only in part | Partially Supported, Minor, Medium | 02, group F, 06, claims.json | F-04 | yes (Contradicted to Partially Supported) |
| 3 | A-07 mixed three statements (c against pressure, c against growth temperature, c as a crystallinity measure) | Split into A-07 (Supported), A-12 (Contradicted, Minor) and A-13 (Unsupported, Minor) | 02, group A, 06, claims.json | A-07, A-12, A-13 | n/a (split; each part judged) |
| 4 | A-08 confidence did not allow for the gaps in its evidence (two of the six thicknesses are not plotted; the panels say Ra and the caption rms) | Confidence set to Medium | group A, claims.json | A-08 | no |
| 5 | The motivation sentence of the abstract ("highly promising platform", "major experimental challenge") had no claim | G-05 added (Unsupported, Minor, Medium) | 02, group G, 06, claims.json | G-05 | n/a (new claim) |
| 6 | Lower end of the alpha_R range over the plotted l_so was 0.9e-12 eV m | Recomputed as 3.81e-20/(2.8 x 12.1 nm) = 1.1e-12; range 1.1 to 3.4e-12 | group F, 06, 05 | F-01, F-02 | no |
| 7 | The three-carrier fit was placed in "Sec. III.C", which the paper does not have (a first correction missed one occurrence in 05, found again in this phase) | "Sec. III.B, p. 10" everywhere | 05 | D-06 (location) | no |
| 8 | Checklist item P-31 (randomisation or blinding) is not applicable to this paper | Dropped; P-1 to P-30 remain and the priorities were adjusted | 01, 05 | none | no |
| 9 | C-025 and C-026 were recorded from metadata only | Abstracts read; status confirmed at abstract level | citations.json, 06 | D-07 | no |
| 10 | The text said that the LAO/STO mobility above 10,000 of [31] was at low temperature; its abstract gives no temperature | Wording removed; D-11 kept at Medium confidence; the limit is stated in Appendix C | ref_31, group D, 06 | D-11, G-04 | no |
| 11 | The first draft of 05_methods.md, written from a compressed summary after the context compaction, misstated details (XPS constraints, contacts and geometry, data availability, the 22.3 nm HLN and the 11.4 and 32.5 nm Hall figures, D-06 numbers) | Rewritten after re-reading 02, 03_scrutiny and the paper | 05 | none | no |
| 12 | Draft errors in the synthesis and the methods file: "26 depart" (it is 27 of 30, with two not judgeable and one met), an unsupported "15 benchmark points", the description of how [61], [55] and [57] were read, a record-check sentence that implied [39] and [40] were checked, a statement on [63] that mixed "comparable" with the mobility, and the condition from [61] | Each corrected to what the files show | 05, 06 | none | no |
| 13 | Quotation marks around paraphrases and around words that are not in the paper | Made verbatim or removed | 01 (P-13, P-15, P-16), group A (A-01, A-05), group B (B-02), group D (D-02, D-10), group F (F-05), group G (G-05), 05, 06 | A-01, A-05, B-02, D-02, D-10, F-05, G-05 | no |
| 14 | (mu B)^2 for 4000 cm2 V-1 s-1 at 9 T was given as 12 | 13 (12.96) | group C | C-01 | no |
| 15 | Film mobility implied at 2 K for constant density was given as 9e4, 3700 times the fixed value | About 8e4, 3250 times (RRR of the 11.4 nm film is 3250; 1/(e n rho0) gives 7.4e4 to 9.1e4) | group D, claims_data, 06, 05 | D-06 | no |
| 16 | D-08 said the density changes by "a factor of 3 to 4 between 2 K and 12 to 20 K"; the 32.5 nm film changes by 1.65 at 12 K | "3.0 (11.4 nm) and 4.4 (32.5 nm) times its value at 2 K" at 20 K | group D, claims.json, 06, 05 | D-08 | no |
| 17 | Not noticed before: Table S1 and Fig. S7(e) label the fifth film 44.6 nm, all other places 41.2 nm | Added to B-08 (verdict unchanged), to Section 4 of the synthesis and to Topic 3 of the methods | group B, 06, 05 | B-08 | no |
| 18 | The 2 K sheet conductance of the 11.4 nm film was given as 32.6 S (rho0 = 3.5e-8); Table S1 (3.53e-8 ohm cm) gives 32.3 S | "About 32 S", with its basis stated in D-06; D-06 trimmed to stay within 350 words | group D, group E, claims_data, 06, 05, 00 | D-06, D-09, E-02 | no |
| 19 | B-08: rho(250 K) of the 44.6 nm row is 9.2 (9.25) and not 9.3; [41] implies 56 and not "about 50" times the main-text A, and "matching Table S1" was too strong | 9.2; "56 times"; "near the table's A" | group B, ref_41, claims_data | B-08 | no |
| 20 | [49] gives 12 to 15e-12 eV m, which is 10 to 12.5 times 1.2e-12, not "10 to 12" | 10 to 12.5 times | group F, ref_49 | F-05 | no |
| 21 | D-04 said that 2.2 to 2.7e15 cm-2 is the density "at 300 K"; the range is 100 to 300 K (Fig. 6(b)) | "at 100 to 300 K (Fig. 6(b))" | group D | D-04 | no |
| 22 | C-01 said that earlier magnetoresistance values are 30 to 100 times larger; they are 33 to 122 times larger than 1225 % | "30 to 120 times" | group C | C-01 | no |
| 23 | Eight claims were located one page off (see section 3) | B-02, B-03, B-04: p. 4; C-01 (main text), C-02 to C-05: p. 7 | claims_data (02, 03, claims.json), 00 | B-02, B-03, B-04, C-01 to C-05 | no |
| 24 | Six short summaries in claims.json differed from their blocks (33 S, 180 %, a factor 3 to 4, 2.76 m0, 4.8e-12, 1.4e-7) | Aligned with the blocks | claims_data (claims.json) | B-08, C-01, D-06, D-08, F-02, F-05 (and the F-01 mass) | no |
| 25 | Defence pass: D-09 said there was no thickness dependence of the 2DEG parameters, overlooking the two films of Fig. 6(c) and 6(d) | D-09 (ii) now states the two-film similarity and why it does not locate the channel | group D | D-09 | no |
| 26 | D-03: the check contained a sentence that is wrong as written ("for the substrate parameters used in D-06, a substrate or 2DEG channel would add only a few percent": those parameters give 0.08 S, seven times the film's 300 K conductance of 0.011 S) and a circular test (the single-band mobility is computed from n and rho, so its agreement with the sheet conductance is an identity). Without them the evidence supports only that electron-like carriers dominate the Hall response at 100 to 300 K; "overwhelmingly" and "negligible" are not tested | D-03 re-judged: Partially Supported, Minor, Medium; C-016 (abstract: strongly temperature-dependent mobilities of doped SrTiO3) added to its basis; G-02 and G-03, which had leaned on D-03 for the 2 K current budget, now cite D-09 and D-06; Section 2 of the synthesis reworded | group D, group G, claims_data, 06 | D-03 (G-02, G-03 wording) | yes (Supported to Partially Supported) |
| 27 | D-07 said that [62] and [64] "were not read"; their abstracts were read (C-025, C-026) | "The abstracts of [62] and [64], the only parts read, give no density or mobility" | group D | D-07 | no |
| 28 | Basis line of D-03 read "Fig. S9, p. 11 and p. 24" | "Fig. 6(b), p. 11; Fig. S9, p. 24" | claims_data | D-03 | no |
| 29 | Six registry records did not pass `verify_citations.py`: the identifier lists of C-003, C-007, C-010 and C-011 made the script compare the preprint year, and the reference text of C-005 and C-012 gave no author | Identifier reduced to the DOI (the arXiv id and URL stay in the note and the url field); authors added to the reference text; 26 of 26 now agree | citations.json, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source carries the status removed or an error type; the two unverified sources are flagged wherever they are used). The superseded wordings (for example 32.6 S, 33 S, "8.9, 9.3", "about 50 times", "30 to 100 times", "9e4" and "3700", "factor 3 to 4", "Sec. III.C", "10 to 12 times", "only a few percent" in D-03, "no angle or thickness dependence", "(D-01, D-03)" and "were not read") were searched for as strings in `00`, `01`, `02`, `03_scrutiny`, `04_references`, `05`, `06`, `claims.json` and `citations.json`, and no occurrence remains.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-024 (the paper's ref [33], Z. Ali et al., Mater. Chem. Phys. 2015): only its record was found. The statements that rest on it are the bulk lattice parameter of 4.007 angstrom and the compressive strain of about -2.5 % that follows from it (A-02, Partially Supported, Minor, Medium; the strain is the upper end of a range of -1.7 to -2.5 % that other values give) and the one-electron-per-cell reference density of 1.55e22 cm-3 that uses the same lattice parameter (D-02, A-10; with the LDA value of 3.971 angstrom it would be 1.60e22 and the comparisons of D-02 and A-10 would not change, see section 2).
- C-012 (erratum to the paper's ref [61], J. Appl. Phys. 139, 2026): only its record was found, and its content is unknown. No claim block uses it. It could change the statement taken from [61] (C-011) about the number of features needed to fit four parameters, which is used in D-06, D-09 and Section 3.1.1 of the synthesis; the verdicts of those claims do not rest on that statement alone, since the paper's own numbers (the channels give 0.10 S against about 32 S measured, 35 % against 1220 % magnetoresistance, and a film mobility fixed 3250 times too low) already show that the fit does not describe the sample.

No verdict of Contradicted and no severity of Critical rests on an unverified source. The review was completed in a single agent that did not use a fresh context for this phase (see the first lines).
