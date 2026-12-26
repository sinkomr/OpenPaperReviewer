# Verification log

Done in a fresh context: no. The whole method was run by one agent in one context because no sub-agent tool was available. The run was also interrupted once by a usage limit after Phases 0 to 5 and the first part of Phase 6/7 data assembly. It was resumed on instruction ("The usage limit has reset: continue your review from where you stopped ... note the interruption in 07_verification.md") from a summary of the earlier context plus the saved files; this verification was therefore done by an agent that had the reasoning behind the phase files, not by a checker without it. Nothing was redone because of the interruption, but the interruption is the reason the claims table (`claims.json`) and the sources table (`citations.json`) were built from the saved scrutiny files and the saved reference files, and compared with them (section 4), instead of being written as each phase finished.

Web access: yes (the arXiv page of the paper, arXiv and publisher abstract pages, OpenAlex abstract records and Crossref records, only for the paper and its references).

## 1. Sources

No source was found to be an error (misattributed, unsupported or nonexistent). Ten sources were not opened and are left unverified; they are listed here because the statements that rest on them must stay marked as such.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Doniach, PRB 24, 5063 (1981), the paper's [1] | metadata | not opened | none | leave unverified; G-03 (Supported, Medium) rests partly on recall |
| C-016 | Emery and Kivelson, Nature 374, 434 (1995), [2] | metadata | not opened | none | leave unverified; G-03 |
| C-017 | Arora et al., Nature 583, 379 (2020), [30] | metadata | not opened | none | leave unverified; A-06 and B-01 (B-01 is Unsupported on the paper's own evidence, so its verdict does not depend on [30]) |
| C-018 | Jiang et al., Nature 573, 91 (2019), [55] | metadata | not opened | none | leave unverified; A-06 and B-01 as for C-017 |
| C-019 to C-022 | [48] Khalaf et al., [49] Carr et al., [50] Xie et al. (the record carries a correction notice, not read), [51] Christos et al. | metadata | not opened | none | leave unverified; A-05 (Supported, Medium: the band-structure mechanism is taken from them, the figure shows only the T_c(D) dependence) |
| C-023 | Palstra et al., PRL 61, 1662 (1988), [65] | metadata | not opened | none | leave unverified; D-03 (Supported, High, which rests on the own digitisation, not on [65]) |
| C-024 | Lee and Ramakrishnan, RMP 57, 287 (1985), [66] | metadata | not opened | none | leave unverified; D-06 (Supported, Medium: the weak-localization argument was made from the field dependence of the slope) |

Valid: C-001 to C-014 (14 sources). C-001 to C-007 were opened in full text; C-008 to C-014 were read at abstract level (C-007 was read at the abstract, the Fig. 2 passage and caption, with the rest skimmed). The record check script (`scripts/verify_citations.py`) was run on all 24 entries: 24 of 24 records exist and agree with the reference text on first author, year and title. Two entries needed a correction in my own text before it agreed (the titles of C-001 and C-003, and the journal year against the arXiv year); both were fixed in `citations.json`. During the script run the agent proxy reported two refused connections (osti.gov and academic.oup.com), which were not requested by me; the script's result did not depend on them.

No verdict of Contradicted or severity of Critical rests on an unverified source. The four Critical findings (B-03, D-09, E-09, G-01) rest on locations in the paper and on C-001, C-003 and C-004, which were opened in full text; the single Contradicted claim (E-01) rests on Figs. 3a, 3b and 3d.

## 2. Numbers

The values read from the figures were taken from the vector drawing of the PDF (marker positions converted to data units with the axis ticks) and are approximate (about ±0.005 T, ±0.02 kΩ, ±2 nA). The table lists every figure the review derived.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Topic 2 | R_Q = 6453.2 Ω | 6453.20 Ω | h/(4e²) with h = 6.62607015e-34 J s and e = 1.602176634e-19 C | yes |
| C-02, C-03 | R_c/R_Q = 0.617 | 0.6167 | 3980 / 6453.2 | yes |
| E-08 | 0.62 R_Q = 4001 Ω | 4001.0 Ω | 0.62 × 6453.2 | yes |
| D-01, D-02 | 6.8 kΩ = 1.054 R_Q | 1.0537 | 6800 / 6453.2 (6.9 kΩ gives 1.069; 6.5 kΩ gives 1.007) | yes |
| A-03 | T_c / T_BKT = 1.14 (14%) | 1.143 | 1.2 / 1.05 | yes |
| C-01 | Isotherm crossing 0.370 to 0.375 T at 4.03 kΩ; spread 0.07 kΩ; B_c 8% below | 0.375 T, 4.039 kΩ, spread 0.070 (B < 0); 0.370 T, 4.025 kΩ, spread 0.065 (B > 0); (0.375 - 0.345) / 0.375 = 8.0% | seven isotherms 0.3 to 1.9 K digitised; search for the field of minimum spread in rho | yes |
| C-01 | At 0.345 T the isotherms rise from 3.80 (0.3 K) to 4.03 kΩ (1.9 K) | 3.81 and 4.03 kΩ (3.79 and 4.03 at -0.345 T); difference 0.21 kΩ | interpolation of each isotherm at 0.345 T | yes (the synthesis difference 0.23 was corrected to 0.21) |
| C-06, C-07 | Window 0.3 to 1.1 K is 0.56 decade | 0.564 decade (ratio 3.67) | log10(1.1 / 0.3) | yes |
| C-07 | With B_c free, best zν near 2.8 (B_c 0.317 T); residual at zν = 2.0 is 44% and at 3.4 is 11% above the minimum; B_c runs from 0.289 to 0.341 T over 2.0 to 3.4 | best zν 2.78, B_c 0.317 T; rss 0.2306 (zν 2.0) and 0.1770 (zν 3.4) against 0.1601 | rerun of the collapse fit on the 450 reconstructed points, R_c fixed at 3.98 kΩ, branch-wise degree-7 polynomial | yes (+44%, +11%) |
| C-07 | Local-slope estimates 1.8 to 2.9 | not recomputed after the interruption; kept from Phase 3 and described as an own, approximate range | n/a | not rechecked |
| D-03 | rho = 7.0 - 1.0 ln(T/K) kΩ (first draft) | rho = 5.18 - 1.00 ln(T/K) kΩ, rms 0.053 kΩ, 0.3 to 2.5 K (0.2 to 3.2 K: 5.20 - 1.00 ln T, rms 0.070) | least squares on the digitised 1 T curve, main panel | no: the intercept 7.0 was a transcription error; corrected to 5.2 (section 6) |
| D-03 | rho, sigma and ln rho equally linear in ln T (rms about 3% of range); Arrhenius worse | 1 T: 0.031, 0.033, 0.028 of the range; Arrhenius ln rho against 1/T 0.094 (3.3 times larger); 0.5 T: 0.039, 0.031, 0.035 and Arrhenius 0.069 (2.0 times larger) | same fits | yes; "three to four times" corrected to "two to three times (three at 1 T)" |
| D-03, D-08 | Local slopes about -0.9 to -1.1 kΩ per e-fold from 0.2 to 3.2 K; -0.27 below 0.2 K; -0.24 above 3.2 K (first draft) | -1.21, -1.21, -0.97, -0.77 (windows 0.2 to 0.4, 0.4 to 0.8, 0.8 to 1.6, 1.6 to 3.2 K); about -0.3 below 0.2 K; -0.54 for 3.2 to 5 K | linear fits of rho against ln T in each window (three to six noisy points) | no: replaced by "between about -0.8 and -1.2", "about -0.3" and "about -0.5" (section 6) |
| D-01 | ln T trend would give about 7.7 kΩ at 0.06 K | 8.0 kΩ | 5.18 + 1.00 × ln(1/0.06) = 5.18 + 2.81 | no: corrected to "about 8 kΩ" |
| D-06, Topic 5 | Slope -0.49, -0.80, -1.0 kΩ per e-fold at 0.5, 0.7, 1 T | -0.492, -0.803, -1.001 | fits over 0.3 to 2.5 K | yes |
| D-06, Topic 5 | d sigma / d ln T = 0.62, 0.87, 0.98 e²/h at 0.5, 0.7, 1 T | 0.622, 0.873, 0.983 | slope of sigma against ln T over 0.3 to 2.5 K divided by e²/h = 3.874e-5 S | yes |
| D-06, Topic 5 | Interaction scale e²/(2π²ħ) = 0.32 e²/h | 1.233e-5 S = 0.318 e²/h | e² / (π h) | yes |
| D-04 | Single-band Hall slope 0.25 kΩ per T at nu = 2.5, 1.3 degrees | 254 Ω per T | lambda = 0.246 nm / (2 sin 0.65 deg) = 10.84 nm; cell area sqrt(3)/2 lambda² = 101.8 nm²; n = 2.5 / area = 2.46e12 cm⁻²; R_H = 1/(n e) | yes |
| D-04 | |R_xy| below 0.12 kΩ for ±1.5 T, under 2% of R_xx at 1 T | 0.12 / 7 = 1.7% | ratio of the Phase 3 readings (the inset was not redigitised after the interruption) | yes |
| E-07, Topic 8 | Pauli estimate 2.2 T for T_c = 1.2 K (1.95 T for 1.05 K); 4.6 T is about twice it | 2.23 T; 1.95 T; 4.6 / 2.23 = 2.06 | 1.86 T/K × T_c | yes |
| E-07 | Zeeman energy at 4.6 T 0.53 meV against singlet gap 0.18 meV | 0.5325 meV; 0.1824 meV | g mu_B B with g = 2, mu_B = 5.788e-5 eV/T; 1.764 k_B T_c at 1.2 K | yes |
| E-09, Topic 1 | Dissipated power at 200 nA of order 0.1 nW | 1.6e-10 W | I² R = (200 nA)² × 4 kΩ = 200 nA × 0.8 mV | yes (stated as an order of magnitude) |
| E-01 | Peak at 58 nA, text value 85 nA; mismatch about 45% | (85 - 58) / 58 = 47% | read from Fig. 3a, 3b, 3d | yes (about 45%) |
| F-01 | Simulated 1 T peak about 5.8 kΩ above baseline against 2.7 kΩ measured | not recomputed after the interruption; kept from Phase 3 (own reading of Fig. 4) | n/a | not rechecked; the text says "about twice" |
| D-02, E-05, Fig. 3 values | 12.6, 5.3, 4.5, 4.2 kΩ peak heights at 0, 0.1, 0.2, 0.3 T; 3.98 and 3.92 kΩ at large current; 6.90 and 6.5 kΩ at 0.06 and 0.2 to 0.3 K; 0.99 to 1.01 R_c up to 2.5 K | Fig. 3e values reproduced: 1.7327 × 3.98 = 6.90 kΩ and 1.6376 × 3.98 = 6.52 kΩ; large bias 0.992 to 1.004 R_c at the lowest temperatures | normalised Fig. 3e markers multiplied by R_c = 3.98 kΩ | yes (Fig. 3a and 3b values not redigitised) |
| B-03, Topic 4 | T* is a change of a few per cent on the 4 kΩ plateau (first draft said 3% to 4%) | the nu = 2.5 curve of Fig. 1b is about 4.0 kΩ near 3 K, about 3.85 kΩ at 5 to 6 K and about 4.1 kΩ at 7.5 K: a dip of about 4% and a rise of about 6% | read by eye from the rendered figure | partly: wording changed to "a few per cent (about 4% below the maximum, about 6% rise)" |
| F-02 | The formula E_C* attributed to [71] is in [72] | text search of the downloaded [71] and [72] | n/a | yes (recorded in `04_references/ref_71.md` and `ref_72.md`) |

## 3. Quotations

All 48 claim texts were compared with the paper text extraction after normalising dashes, line-break hyphenation and spacing. Forty-four match after normalising dashes, line-break hyphenation and spacing. The other four differ only in extraction artefacts of the PDF, not in wording: A-03 (a non-breaking hyphen and an en dash in "Berezinskii-Kosterlitz-Thouless" and "long-range"), A-07 (a stray page-footnote digit inside the paper's sentence), D-08 (the paper's "T = T_Δ" renders as "T∆" in the claim text), and F-02 (a subscript, "coh" on the symbol J). No claim text exceeds 60 words, and all locations were checked against the pages given in `00_extraction.md`. The quotations in the scrutiny files and the synthesis are taken from the same claim texts.

The quotations in `citations.json` were compared with the downloaded texts (C-001 to C-007) and with the stored abstract records (C-008 to C-014). C-002 and C-006 match exactly. C-001, C-004, C-005 and C-007 match apart from the two-column layout of the arXiv text extraction (words from the other column and line-break hyphens); the sentence reads continuously in the source. The C-003 quotation was shortened to a continuous stretch ("This insulating regime is therefore fundamentally different from the Bose insulators") because the source has superscript reference numbers inside the longer sentence. C-008 to C-014 match the OpenAlex abstract text except that mathematical symbols were rendered in plain text (for example nu, z and the plus-minus sign).

## 4. Consistency

The verdict, severity, confidence and blocked-by list of every claim were extracted by a script from the 48 blocks of `03_scrutiny/group_A.md` to `group_G.md` and compared with `claims.json`: all 48 agree. The basis entries of `claims.json` are those of the scrutiny blocks (claims without a basis line in the block, mostly Supported ones, carry a `paper:` location chosen from the block text). Appendix A of the synthesis was generated from `claims.json` and so agrees with it. The synthesis section 9 table was checked against the claims table: A-06 Supported (established), B-03, D-09, E-09 and G-01 Unsupported/Critical (not established), C-03, C-05, C-07 and D-02 Partially Supported/Major (established in part), E-06 Cannot Evaluate/Major (not assessed). The group summaries give 16 Supported, 12 Partially Supported, 14 Unsupported, 1 Contradicted and 5 Cannot Evaluate, which agrees with `claims.json`. The number of Critical findings (4) and the blocked claims (B-04, B-05, E-07, E-10, G-01) agree between the synthesis and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-03 (6 K pairing scale) | T* is defined by the departure from the Fermi-liquid form and is traced across fillings in Fig. 1d; the 6 K scale recurs in Figs. 2a and 3e, and the wording is "indicative", so no direct probe is needed | yes, in 3.1.1: the three appearances are the same plateau in resistance data; the criterion is a slope change of a few per cent; the symbol marks a different event at nu = 1.62 | none |
| B-04, B-05 | These follow from B-03 and are hedged ("premise") | yes: blocked by B-03 and judged on the same grounds | none |
| D-09 (localized-pair Bose insulator) | Four observations taken together are only consistent with bosons, the weak-localization alternative is excluded (D-06), R_c is near R_Q, and the model fits the zero-bias line shape | yes, in 3.1.2: each observation has a fermionic reading (C-002, C-003), the exclusion in D-06 is narrow (orbital weak localization only), and the model's insulating channel is the electron form | none |
| E-09, E-10 (large-bias regime) | The equality of two curves at 4 kΩ from 0.06 to 2.5 K and for B up to 1 T is not what heating gives; R_c is also the crossing | yes, in 3.1.3: the same value is the normal-state resistance at all fields above 3 K and at B_c; no electron-temperature estimate or bias scaling is shown; the same-class study ruled out heating by crossing points in the current | none |
| G-01 (organizing principle) | The abstract sentence is a summary of the whole set of results and the claim sections are hedged ("scenario") | yes, in 3.1.4: the claim is blocked by the three Critical findings; the paper's own wording uses "establish" | none |
| C-03, C-05 (universal R_c, bosonic SIT) | Replication across contacts and a second sample is in the SM; the paper states that R_c need not be strictly universal; a crossing with a finite-temperature collapse is the accepted definition of a SIT | partly: the SM was not supplied, so those parts are Cannot Evaluate (C-09, C-10); the caveat in the paper is quoted | none: the verdicts are Partially Supported, not Unsupported, because the SIT with scaling is credited |
| C-07, C-08 (exponent) | zν = 2.3 is a fit, and the percolation reading is an interpretation offered with a citation | yes: Partially Supported for the value (the data are consistent with 2.3), Unsupported for the interpretation (only a numerical coincidence); own refit shown | none |
| D-02, D-07 (quantization, ln T mechanism) | "Nearly" qualifies "quantized"; [67] is cited for the logarithm, not for pairs | yes: Partially Supported; the paper's step from [67] to pair phase fluctuations is flagged | none |
| E-03 (zero-bias anomaly) | The text calls the peak a ZBA "naturally interpreted", cites a pair precedent [36] and builds a model | yes: Partially Supported; pair and electron precedents are given with sources | none |
| E-06, E-07 (in-plane identity) | The evidence is in SM Note 7 | yes: E-06 is Cannot Evaluate for that reason, and E-07 is blocked by it; the Pauli-limit point is the reviewer's own | none |
| F-02, F-04 (model, puddles) | The model is phenomenological and Fig. 4c is labelled "qualitative agreement" | yes: the verdict is on the causal claim, not on the qualitative agreement, which is Supported (F-01) | none |
| G-02 ("clean platform") | "Clean" is relative to chemical disorder in films | yes: the paper offers no disorder measure and its interpretation uses disorder | none |
| C-09 (Major, Cannot Evaluate) | Contact-pair repeats show the transition is not a contact artefact | yes: contact pairs in one sample are not independent samples; the SM was not supplied | none |

No finding was lowered in the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The intercept of the ln T fit was written as 7.0 (a transcription error); the local slopes, the Arrhenius ratio and the extrapolated resistance at 0.06 K came from a different binning | Recomputed from the digitised 1 T curve: rho = 5.2 - 1.0 ln(T/K) kΩ; slopes between about -0.8 and -1.2 kΩ per e-fold (0.2 to 3.2 K), about -0.3 below 0.2 K and about -0.5 for 3.2 to 5 K; Arrhenius two to three times worse; ln T trend gives about 8 kΩ at 0.06 K | `03_scrutiny/group_D.md` (D-01, D-03, D-08), `06_synthesis.md` | D-01, D-03, D-08 | no (the ln T behaviour, its range, and the inference are unchanged) |
| 2 | "3% to 4%" for the T* feature | Replaced by "a few per cent (about 4% dip below the 3 K maximum, about 6% rise to 7.5 K)" | `03_scrutiny/group_B.md`, `05_methods.md`, `06_synthesis.md`, `claims.json` | B-03 | no |
| 3 | (Before the interruption) the B-05 sentence about a "high-field normal resistance" | Replaced by the zero-field resistance above T_c and the convergence above about 3 K | `03_scrutiny/group_B.md` | B-05 | no |
| 4 | (Before the interruption) D-08 listed "Blocked by: B-03" | Removed: the claim rests on Fig. 2a alone | `03_scrutiny/group_D.md` | D-08 | no |
| 5 | (Before the interruption) the group E summary counts and the dissipated-power wording | Counts corrected (2 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 2 Cannot Evaluate); power stated as 200 nA × 0.8 mV, about 0.1 nW | `03_scrutiny/group_E.md` | E-09 | no |
| 6 | (Before the interruption) F-04 described [64] too loosely | Reworded to match [64]: quantum Griffiths phase of rare superconducting regions in B⊥ and a Griffiths-free in-plane transition | `03_scrutiny/group_F.md` | F-04 | no |
| 7 | Reference text of C-001, C-003 and the identifier for four arXiv entries did not match the Crossref or arXiv record (titles and preprint year) | Titles corrected; identifiers set to the DOI for published works; year added to C-003 | `citations.json` | none | no |
| 8 | The synthesis said "used correctly" about [69] and wrote "[C-004]" with brackets; "A(T)" for the exponent plot; "one-atom-thick" for a trilayer | Reworded | `06_synthesis.md` | none | no |

Final sweep: after the corrections, a search of the phase files (outside this log, which quotes them) for the old statements (the intercept 7.0, the slopes -0.24 and -0.27 as stated, "7.7 kΩ", "3% to 4%", "3-4%") found no remaining use of them. No source was marked as an error, so no sweep for an erroneous source was needed.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: [1] and [2] (C-015, C-016: the background statement G-03); [30] and [55] (C-017, C-018: the symmetry-breaking attribution behind A-06 and B-01, where B-01 is Unsupported on the paper's own evidence); [48] to [51] (C-019 to C-022: the ATTG band-structure statement in A-05); [65] (C-023: the activated-form citation in D-03); [66] (C-024: the weak-localization citation in D-06). None of these carries a Critical or Contradicted verdict.

Other limits that bear on how far the review can be relied on are in Appendix C of the synthesis: the Supplemental Material was not supplied; one agent did all phases in one context; seven sources were read at abstract level only.

The instruction received after the interruption was recorded in `prompt.md` under "Later instructions".
