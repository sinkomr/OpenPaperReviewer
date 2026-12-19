# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Mechanical checks: `verify_citations.py` on the draft table gave 20 matches and 1 entry without identifier (C-021); the one notice is a publisher correction on C-013 (record only). After the additions below the table has 30 entries: 26 records match, 4 have no identifier (C-021, C-029, C-030, C-031). `build_claims.py` found 43 of 44 claim texts exactly in the paper text and C-06 only with numbers and symbols ignored (checked by hand in section 3).

Sources opened again in this phase: C-001 and C-002 (arXiv full texts from the work folder), C-003, C-004 and C-014 (full texts), C-005 (Crossref abstract), C-009 and C-010 (arXiv abstract pages, fetched). C-006 (ref 34) could not be opened (no open copy reached; the search page of arXiv returned nothing) and stays unverified.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zalewski et al., arXiv:2607.08519 | full_text | valid, but the review overstated it: its hybridization of crystal-field states with Raman phonons is for modes near 3.2 and 8.8 THz, not shown for 2.35 THz | overreach in use (not a citation error) | patched: C-03, D-07, F-01 blocks and I-1 narrowed; status stays confirmed |
| C-014 | Chaudhary et al., arXiv:2306.11630 | full_text | valid; quotation replaced by the sentence that actually supports D-01 (moment inversely proportional to T); access raised from abstract to full_text | none | citations.json patched |
| C-004 | Merlin, arXiv:2404.19593 | full_text | valid; D-01 said Merlin "derives the same Curie-like dependence", the text says the field dependence in CeF3 follows the average moment of the ions | wording | D-01 block patched |
| C-010 | Wang et al., arXiv:2507.12689 | abstract | valid; published title is "Optical centrifuge with zero rotational acceleration", PRA 112, 053102 (Crossref, doi:10.1103/tznp-lsvm) | none | note added |
| 9 sources missing from the table | refs 10, 45, 48, 50, 51, 55, 56, 57, 66 named in the Phase 1 triage | metadata (6) or none (3) | not in citations.json | omission | added as C-023 to C-031, status unverified; the six with DOIs were looked up and match |

Valid: C-001, C-002, C-003, C-004, C-005, C-009, C-010, C-014 (8 sources; quotations verbatim, support the statement the review attaches to them; C-001's quotation keeps "cm-1" for the superscript). Unverified: C-006, C-007, C-008, C-011, C-013, C-015, C-016, C-017, C-018, C-019, C-020, C-021, C-022, C-023 to C-031 (22 sources).

## 2. Numbers

Readings re-taken from the 300 dpi crops by locating the markers (pixel analysis, axis calibrated on the ticks). Fig. 3A readings agree with the table in group C within 0.4 µrad, Fig. 3B and Fig. 4A within the stated reading uncertainty, Fig. 1B gives a 7 T splitting of 2.35488 − 2.34826 = 0.00662 ± 0.0016 THz (review 0.0067).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 (I-3), fit of Fig. 3A | χ² 3.3, 3.3, 2.8 (LP) for τs = 10, 30, 74 ps; 17.8, 58.8 at 150, 250; "equal χ² for 10 to 74 ps" | LP 3.5, 3.4, 3.0, 18.2, 59.4; RP 7.6, 7.6, 11.0, 42.4, 97.4; both helicities: 11.1 (2–40 ps), 14.0 (74), 23.3 (100), 60.6 (150), 156.8 (250) | linear ODE dM/dt = −M/τs + n(t), amplitude free per trace (linear least squares), σ = 1.5 µrad, sech² 139 ps FWHM, τph = 281 ps, pump centre at 0 | yes for the plateau; 74 ps is Δχ² = 2.9 above the minimum, not equal; refined statement entered |
| C-04, drive shape | not tested | Gaussian envelope: 11.1 (≤40), 13.9 (74), 156 (250); drive ∝ I instead of I²: 11.1 (≤30), 15.7 (74), 166 (250); amplitude-driven, n = Q²: 11.1 (≤30), 17.9 (74), 193 (250) | same, source term sech²(t)^k or Gaussian^k; Q-driven variant with dQ/dt = −Q/2τph + I | conclusion independent of drive shape: Δχ² ≤ 0.3 for τs ≤ 40 ps in all variants; the 2σ upper bound varies from ≈65 to ≈80 ps; with τph = 250 ps it moves to ≈100 ps, with the pump centre 100–200 ps after the delay origin it falls to 25–50 ps; no lower bound |
| C-05 (b) | linear 22.5, E² 4.2, E³ 1.3 (4 dof); exponent 2.8 ± 0.55 | with review error bars 22.7, 4.3, 1.3, 2.84 ± 0.55; with errors re-measured 21.5, 4.0, 1.2, 2.85 ± 0.58; with energy errors folded in 20.6, 3.1, 0.9 | χ² = Σ((y − A·E^p)/σ)², weighted least squares, free exponent by curve_fit | yes |
| D-01 (c) | a/T: a = 75 ± 9 (10^-3 THz·K), χ² 2.5/9; constant 14.7/9; a/T + c: c = 0.5 ± 1.0 | 75.4 ± 8.7, 2.51; 3.65 ± 0.46, 14.71; c = 0.47 ± 1.02 | weighted linear least squares on the ten points | yes |
| D-01, g needed | "g ≈ 4.3 for a saturation of 0.008 THz" | g = 4.3 gives 0.0058 THz at 11 K (measured 0.0071 ± 0.0014, 0.9σ); g = 6.6 reproduces 0.0071 exactly; g = 1 gives 0.0017 | 0.008·tanh(g·0.6717·7/(2·11)) | partly: "needs g ≈ 4.3" loosened to "g of several, 4.3 within 1σ" |
| C-06 (d) | sech² 0.056% at 350 ps; Gaussian 2 × 10^-8; tail decay 39 ps | sech²: a = 139/(2 acosh √2) = 78.85 ps, 4e^(−2·350/78.85) = 5.58 × 10^-4; Gaussian 2.3 × 10^-8; tail constant a/2 = 39.4 ps; at 300 ps sech² is 0.198%; Gaussian reaches 0.06% already at 227 ps | direct | yes; the 300 ps point is outside the paper's 0.06% criterion (added to C-06) |
| D-05 (e) | 1 + 2n = 1.0, 1.4, 1.6 at 1.4, 30, 40 K; τph factor ≈2.8 | hν/k = 56.4 K; 1.000, 1.360, 1.646; τph = 98.6 ps, factor 2.85, exp ratio 0.1000 | n = 1/(exp(56.4/T) − 1); 1/τ' = 1/281 + ln10/350 | yes |
| A-02 (f) | 13.996 GHz/T; μB·B/h = 0.0980 THz; moment 0.068 or 0.034 | 0.0980 THz; 0.00662/0.0980 = 0.0676 (0.0684 with 0.0067); 0.0338 (0.0342) | direct | yes; splitting 0.00662 ± 0.0016 THz from the crop |
| A-02 | nuclear magneton 5.4 × 10^-4 μB, two orders below | 1/1836 = 5.45 × 10^-4; 0.068/5.45 × 10^-4 = 125 | direct | yes |
| B-09 (g) | 1/422 fs = 2.370 THz, 0.8% above 2.3512 THz | 2.3697 THz; 425.3 fs; +0.79% | direct | yes |
| C-05 / E-04 (g) | 3 × 796 nm = 4.67 eV against 4.5 eV | 1.5576 eV × 3 = 4.673 eV | 1239.84/796 | yes |
| E-01 (g) | peak power 3.3 × 10^5 W, area 7.1 × 10^-6 cm², ≈30 µm | sech²: E/(2a) = 0.881 × 49 µJ/139 ps = 3.11 × 10^5 W, 6.6 × 10^-6 cm², 29 µm (the draft used the Gaussian factor 0.94) | P/I with I = 47 GW/cm² | corrected (6% error, no verdict affected) |
| E-03 (g) | 20 mT/10 µT = 2000 | 2000 | direct | yes |
| B-03 (random) | exp(−300/281) = 0.34; exponential fits to the Faraday tail 295 and 238 ps | 0.344; 294 ± 25 and 239 ± 18 ps | curve_fit on the 7 readings, σ = 1.5 | yes (the RP fit is 2.3σ below 281 ps; wording "within the scatter" is loose, not changed) |
| B-04 (random) | 281/6 ≈ 47; 281/0.6 ≈ 470 | 46.8; 468 | direct | yes |
| D-03 (random) | factor 6 from 24 to 32 K, 1.3 for 1/T | 19/3 = 6.3; 32/24 = 1.33 | direct | yes |
| A-03 (random) | 6 ps ↔ 0.053 THz; width 0.03–0.04 THz gives 8–11 ps | 1/(π·6 ps) = 0.053 THz; FWHM measured on the crop 19–21 px at 62 px per 0.1 THz = 0.031–0.034 THz, 9.4–10.3 ps | direct | yes |
| E-02 (random) | V·L ≈ 5 rad/T for 51 µrad and 10 µT | 5.1 rad/T | direct | yes |

## 3. Quotations

All 44 claim texts were matched mechanically (43 exact, C-06 with numbers ignored). C-06 was checked by hand against the 300 dpi page image: the text is verbatim except that the paper prints "sech²" and the registry has "sech"; the "= 350 ps" and 0.06% are as stated.

Every other double-quoted passage in the review files was matched against the paper text and the opened sources. Not verbatim and corrected: "previously overlooked" (paper: "has previously been overlooked", in 00, 01, group A, synthesis); "longer spin lifetime at 1.4 K" (paper: "longer spin relaxation lifetime observed at 1.4 K", 01); "resonance matches 2.35 THz" (paraphrase, group B); "to an order of magnitude" (paper: "the correct order of magnitude", group D); "after carefully subtracting the trivial OIFE …" and "subtraction of OIFE from each individual beam" (shortened, 00 and 05); "Consistent with PIFE" and "much larger than nuclear" (labels in quotation marks, synthesis and group A). Left as they are: the arXiv listing variant "consistent with phonon inverse Faraday effect" (no "the"; stated as the listing's wording), "strong spin-phonon coupling" (hyphen lost in extraction), cm-1 (superscript).

Page locations (PDF pages): the main text starts on p. 2 and many passages the review placed on "p. 2" are on p. 3, and the 10 µT, 20 mT, Verdet and 4.5 eV passages are on p. 10, not p. 9. Corrected in the registry (B-03 pp. 2–3, B-04 p. 3, C-02 pp. 6–7, C-05 p. 3, E-02, E-03, E-04 p. 10, F-01 and F-02 p. 3) and in the blocks and tables that cite them (groups B, C, D, E, F; 00, 01, 05). The Fig. 2A lock-in text was moved from p. 4 to p. 5. Not located again one by one: pages of the extraction's methods summary other than those listed.

## 4. Consistency

Scrutiny blocks and claims.json agree on verdict, severity, confidence, tier and headline for all 44 claims (build_claims.py: 0 problems). The synthesis Appendix A table agrees with claims.json for all 44 rows after the repairs; the ten headline rows of section 9 are the ten headline claims. Differences found: the group summaries of B (5 Supported, is 6), C (3, is 4) and F (3 Partially Supported, is 4) miscounted their blocks; corrected. Counts now: 18 Supported, 13 Partially Supported, 7 Unsupported, 6 Cannot Evaluate; 4 Major, 22 Minor, 18 none. Each Major claim (C-03, D-07, F-01; D-04) is in exactly one issue heading (I-1, I-2).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | p. 7 excludes Kerr, polarization drag and OIFE; a helicity-odd rotation ∝ n(t) in a 4f paramagnet is a spin signal; p. 9–10 the quasi-static estimate has the right order of magnitude and the 10 µT is derived from the rotation; Fig. 4A shows the phonon senses the spins, so by reciprocity the spins sense it | partly: the review covers the first and third points (C-07, C-08, D-02, E-02); it wrongly said the rotation is not converted to a field | answered with evidence; statement corrected (the paper does convert to an effective field with an extrapolated Verdet constant); verdict and severity kept (Partially Supported, Major) | pp. 7, 9–10 do not separate a lattice gyrotropy proportional to n(t) from spin magnetization; Fig. 4A shows coupling of the phonon to spins (D-01), not that the 350 ps Faraday signal is its inverse |
| C-04 | the fit may use earlier delays and the measured n(t) rise; τs is a fitted quantity | yes (Alternatives); the numbers hold (plateau for τs ≤ 40 ps, upper bound only) | severity lowered Major → Minor; verdict Unsupported kept | Abstract (p. 1, lifetime "more closely matches the paramagnetic spin dynamics") and p. 3 ("surpasses the paramagnetic spin relaxation time") stand for any τs of order 100 ps or less, so what changes is a number and its uncertainty, not a conclusion (p. 6 also says τs "prominently influences both the temporal evolution and the magnetization amplitude", which the shown window does not test) |
| D-04 | wording is "consistent with", caption hedges ("is attributed", "may be caused"), p. 9 allows a Zeeman-dependent τs | partly (the review calls it weak) | answered with evidence; kept Partially Supported, Major (headline rule) | p. 9, "Figure 4B further distinguishes the PIFE, OIFE, and mechanical Faraday mechanisms", is not supported: at fixed delay the signal ∝ n(350 ps)·τs |
| D-05 | decay rate rising with temperature is generic (refs 8, 44); caption words it as an attribution | yes (the review says it is true physics) | severity lowered Major → Minor; verdict Unsupported kept | Fig. 4 caption, p. 9 ("is attributed to a shorter phonon lifetime"): an explanation offered as such; the substantive problem is carried by D-04 |
| D-07 | p. 4–5: only the phonon resonance appears in the 1–7 THz scan, which contains the lowest crystal-field transition; p. 8: flat OIFE spectrum, hybrid term small unless near-resonant, coherent term cannot last 300 ps; 1.96 THz null | partly (D-08 and the coherence point yes; the near-resonance argument and the scan statement not credited) | answered with evidence; ref 21 overreach narrowed; kept Partially Supported, Major (headline rule) | p. 8 covers the coherent hybrid term and direct excitation; it does not cover the CEF admixture of the phonon population, where the smallness of the admixture is argued only from the small Zeeman splitting (qualitative) |
| F-01 | the p. 8 argument plus resonance and null | yes (D-07, C-03) | kept Partially Supported, Major | the three named routes are separable in principle (p. 8) but no Faraday spectrum across phonon and crystal-field frequencies and no spin-free crystal is shown (Fig. 3, p. 7) |
| F-02 | p. 4–5: no other mode is resonantly excited, so no other Faraday response arises | partly; this was not in the review | verified: main text has Faraday data at 2.35 and 1.96 THz only (Fig. 3) and Fig. 1A puts the other Eg pairs at 9.5, 11.3, 11.9 THz, above the 1–7 THz scan, so verdict Unsupported stands; severity lowered Major → Minor | Abstract (p. 1) and summary (p. 10) make no use of the comparison; every conclusion stands once the sentence on p. 3 is dropped or pointed to the supplement |

Changes of severity: C-04, D-05, F-02, each Major → Minor, for the reasons in the table. No verdict, confidence or headline flag changed. One error that strengthens a finding was looked for and not found; the review's statements on F-02 (no Faraday data on other phonons) and on C-04 (window starts at 300 ps, Fig. 3A) were confirmed from the figures.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Nine sources named in the Phase 1 triage had no entry | added C-023 to C-031 (unverified) | citations.json, 06_synthesis (Appendix B, section 6) | none | no |
| 2 | C-014 quotation did not support D-01 and access understated | quote replaced, access full_text | citations.json | D-01 | no |
| 3 | Notes missing on C-001, C-002, C-003, C-004, C-005, C-009, C-010, C-013 | notes added | citations.json | – | no |
| 4 | Synthesis header said eight sources were opened and gave no breakdown | breakdown by access level, 30 sources | 06_synthesis | – | no |
| 5 | Rotation said not to be converted to a magnetization | corrected: converted to an effective field with an extrapolated Verdet constant (p. 10) | group_C (C-02, C-03), 06_synthesis I-1 | C-02, C-03 | no |
| 6 | Ref 21 used as if it showed mixing for the 2.35 THz mode | narrowed to modes near 3.2 and 8.8 THz | group_C, group_D, group_F, 06_synthesis | C-03, D-07, F-01 | no |
| 7 | C-04 refit statement and severity | refined numbers, severity Minor | group_C, 05_methods, 06_synthesis (I-3 moved to section 4), claims.json | C-04 | severity Major → Minor |
| 8 | D-05 severity | Minor, numbers rechecked | group_D, 06_synthesis, claims.json | D-05 | severity Major → Minor |
| 9 | F-02 severity; the review omitted that the paper says other Raman modes exist in the range but were not resonantly excited | Minor; text added | group_F, 06_synthesis (I-4 moved to section 4), claims.json | F-02 | severity Major → Minor |
| 10 | Page locations (see section 3) | corrected | 02_claims_registry, groups B–F, 00, 01, 05, claims.json | B-03, B-04, C-02, C-05, E-02, E-03, E-04, F-01, F-02 | no |
| 11 | Non-verbatim quotations | corrected (section 3) | 00, 01, 05, groups A, B, D, 06_synthesis | A-02, A-08, D-02 | no |
| 12 | Peak power for 49 µJ used the Gaussian factor | 3.1 × 10^5 W, 6.6 × 10^-6 cm², 29 µm | group_E | E-01 | no |
| 13 | Group summaries miscounted verdicts (B, C, F); D-01 g-factor and Merlin wording; C-06 300 ps point; D-02 and D-04 defence notes | corrected or added | groups B, C, D, F | B, C, D, F blocks | no |
| 14 | 06_synthesis Appendix A and Appendix B | regenerated rows for C-04, D-05, F-02 and the added sources | 06_synthesis | – | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source in citations.json has status removed or corrected; the one overreaching use (C-001 for the 2.35 THz mode) was narrowed in every file that mentioned it (groups C, D, F and the synthesis).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref 34: the Stokes/anti-Stokes selection rule behind B-02 and the centrifuge description in B-08, so B-02 stays at Medium and B-08 at Low confidence); C-007 (ref 40: A-04, A-08); C-008, C-015, C-016 (refs 23, 24, 41: A-07 rests on the description in C-001, A-08 stays Low); C-011, C-017 (refs 70, 71: E-02 and D-02, both Cannot Evaluate); C-013 (ref 44, publisher correction on record: A-06, D-05); C-018 to C-022 (benchmark references of the Phase 1 checklist: P-24 to P-28, the A-02 definition note and C-08); C-023 to C-031 (the paper's own refs named in the triage; no verdict rests on them). No verdict of Contradicted or severity of Critical exists, so none rests on an unverified source. The four Major findings (C-03, D-04, D-07, F-01) rest on the paper's own figures and text and on C-001 and C-002, which were opened.
