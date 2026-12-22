# Verification log

Done in a fresh context: yes (a separate agent, given the phase files but not the reasoning that produced them)
Web access: yes

Mechanical checks were run before reading the review files. The record lookup on `citations.json` found all 11 records matching (first author, year and title; for C-004 and C-005 the title appears in MathML in the record and was compared by hand: both agree). The claim check matched 61 of 64 claim texts exactly, 2 as words only (D-07, D-12) and 1 not at all (F-08); `claims.json` was built from the registry and the blocks.

## 1. Sources

No source has the result error. Sources whose content could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Panda et al., J. Alloys Compd. 1061, 187369 (2026) [ref. 9] | metadata | could not open | — | keep as unverified; no Critical, Major or Contradicted finding has it as its basis (statements about FeRuMnSi rest on the paper's Table I) |
| C-009 | Shtrikman & Wohlfarth, Phys. Lett. A 85, 467 (1981) [ref. 55] | metadata | could not open | — | keep as unverified; cited only to say it was not read |
| C-010 | Tholence, Physica B+C 126, 157 (1984) [ref. 56] | metadata | could not open | — | keep as unverified; cited only to say it was not read |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-011 (8 sources).

- C-001, C-003, C-004, C-005, C-006 carry Critical, Major or Contradicted findings. Each was opened again in full text (the arXiv versions in the work folder), and each quotation and statement the review uses was found: ref. [12]'s rejection of the B2 model, its Table I occupancies, the XRD signature "(111) is absent and the (200) peak is present", "Mn atoms are distributed in 3-sites (4a, 4b and 4c)", 0.80 µB/f.u. at 70 kOe, HC ≈ 4 kOe, β = 0.25, Ea/kB = 40.2 and T0 = 14.9; Topping & Blundell's VF form and their remark that a re-entrant spin glass may not be "a true spin glass state"; Malinowski et al.'s fixed-Tg fit and canonical τ0 of 10⁻¹²–10⁻¹⁴ s; Bag et al.'s Tholence values (≈ 0.06, 0.076), CuMn 0.005, zν′ 4–12, and the ZFC protocol with M(t) = M0 − Mg exp; Bainsla & Suresh's same-period XRD remark, and the absence of the Mn/Ge radii from the arXiv text.
- C-007: the recorded quotation was found in the full text and supports the convention statement.
- C-008 and C-011 had been reached as records only. In this phase their abstracts were reached (OpenAlex record; C-011 also via its publisher abstract page). C-008's abstract supports the review's use of SQS as the standard model of random disorder. C-011's abstract supports the statement that ref. [20] concerns Co2MnGe with Ga for Ge, and says nothing on a change in ordering, so G-04 stays Cannot Evaluate. Both are now confirmed at abstract level.

## 2. Numbers

All recomputed with a short script from the readings recorded in the blocks; the Fig. 5(c), 5(d), 4(a), 4(b), 6 and 7(b) readings were checked against the figure crops.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-2 (abscissa of Fig. 5(d)) | x + log10 ν = 7.76–7.77; ν0 ≈ 5.8 × 10⁷ Hz | 7.757, 7.769, 7.767, 7.766, 7.766, 7.761 | x = 5.77, 5.20, 4.88, 4.72, 4.19, 3.93 plus log10 of 97, 371, 771, 1111, 3771, 6771 Hz; 10^7.765 = 5.8 × 10⁷ | yes |
| D-08, I-2 (fit on that abscissa) | slope −0.491 ± 0.048 K, intercept 75.30 K | −0.491 ± 0.048 K, 75.30 ± 0.23 K | least squares, Tf against x | yes |
| D-08 (Eq. (11) as written) | Ea/kB ≈ 26 ± 1 K, T0 ≈ 70.6 K (ν0 = 5.8 × 10⁷ Hz); 41 ± 2 K, 70.0 K (10⁹ Hz) | 25.8 ± 1.2 K, 70.57 K; 41.1 ± 2.3 K, 69.95 K | Tf against 1/ln(ν0/ν) | yes |
| D-09 | 75/0.49 = 153; corrected T0/(Ea/kB) ≈ 1.7–2.7; Ea/kBT0 ≈ 0.4–0.6 | 153.1; 2.74 and 1.70; 0.36 and 0.59 | from the two fits above | yes |
| D-10 | paper's T0, Tf give −0.033; corrected ≈ 0.03–0.04 | (72.5 − 75)/75 = −0.0333; 0.028–0.037 (Tf = 72.55 K) | (Tf − T0)/T0 | yes (0.028 rounds to 0.03) |
| D-05, I-3 | Tg = 71.7 K: zν′ 5.7 ± 0.3, τ0 ≈ 10⁻¹⁴ s; Tg = 72.40 K: 2.17, 3 × 10⁻⁹ s, abscissa −2.68 to −1.85; Tg 72.26 K: ≈ 3.0, 10⁻¹⁰ s; 72.45 K: 1.8, 10⁻⁸ s | 5.74 ± 0.32, 1.1 × 10⁻¹⁴ s; 2.17 ± 0.10, 2.8 × 10⁻⁹ s, −2.68 to −1.85; 2.98, 1.2 × 10⁻¹⁰ s; 1.83, 1.2 × 10⁻⁸ s | log10 τ = log10 τ0 − zν′ log10[(Tf − Tg)/Tg], τ = 1/(2πν) (log τ −2.78 to −4.63; Fig. 5(c) reads −2.82 to −4.67, abscissa −2.69 to −1.85) | yes |
| D-07 | Ea/kB ≈ 2.6 × 10⁴ K, τ0 ≈ 10⁻¹⁵⁸ s | 2.60 × 10⁴ K, 10⁻¹⁵⁸·⁴ s (end points); least squares 2.4 × 10⁴ K, 10⁻¹⁴⁷ s | ln(6771/97)/(1/72.55 − 1/73.42) | yes |
| D-03 (random pick) | S = 0.0065 | 0.00650 | (73.42 − 72.55)/[72.55 × log10(6771/97)] | yes |
| E-01, I-5 | demagnetization limit 0.26 emu/g; Fig. 6 ≈ 40 times it | 0.259 emu/g; 42 | M = H/N = 10/(4π/3) = 2.39 emu/cm³; ρ = 4 × 284.48/(6.022 × 10²³ × (5.898 × 10⁻⁸)³) = 9.21 g/cm³; 11/0.259 | yes |
| E-01 | tw = 10⁶ s is 11.6 days | 11.57 days | 10⁶/86400 | yes |
| F-03, I-6 | 1 µB/f.u. = 19.63 emu/g; 0.61 emu/g = 0.031 µB/f.u.; 1.64 µB/f.u. = 32 emu/g (53 times) | 19.63; 0.0311; 32.2 (52.8 times) | 5585 emu/mol / 284.48 g/mol | yes |
| F-03, I-6 | Fig. 4: 1.61 µB/f.u. (0.1 T), 1.79 µB/f.u. (1 T); Fig. 6: 0.5–0.63 µB/f.u. | 1.62 (χ = 9.03 emu mol⁻¹ Oe⁻¹ × 1000 Oe), 1.79 (1.00 × 10⁴ Oe); 0.51–0.63 | M/5585 emu/mol; 10 and 12.4 emu/g / 19.63 | yes |
| G-02, I-1 | mean site entropy ≈ 0.84 kB vs ln 2 = 0.69 | 0.844 (4a 0.692, 4b 0.959, 4c 1.097, 4d 0.628) | −Σ p ln p per site from ref. [12] Table I (4a Ga 47.6/Mn 52.4; 4b Mn 14.1/Ga 56.4/Fe 29.5; 4c Fe 34.7/Ru 34.6/Mn 30.7; 4d Ru 67.9/Fe 32.1 %) | yes |
| A-04, I-8 | I111/I200 ≈ 4.0 ordered, 0.5 Fe–Ru mixed, 3.5 Mn–Ge mixed, 4.9 Fe–Mn mixed | 4.02, 0.53, 3.49, 4.88 | f ≈ Z (26, 44, 25, 32); \|F111\|² ∝ (fFe − fRu)² + (fGe − fMn)², \|F200\|² ∝ (fFe + fRu − fMn − fGe)²; multiplicity 8/6; Lorentz-polarization at Cu Kα, a = 5.898 Å | yes |
| G-09, I-1 | Si/Ge lattice parameters differ by 2% | 2.3% | (5.89 − 5.76)/5.76 | yes |
| G-07 (random pick) | T0/Tf ≈ 0.97 (Ge), 0.35 (Ga), 1.18 (Si) | 0.973, 0.351, 1.176 | 70.57/72.55; 14.9/42.5; 10/8.5 | yes |
| G-06 (random pick) | f = 1.02, 2.62, 1.26 | 1.019, 2.629, 1.261 | 178.4/175, 107.8/41, 203.1/161 | yes |
| E-02 (random pick) | (t/τr)^β ≈ 3.0, e⁻³ ≈ 5% | 3.04, 4.8% | (1.44 × 10⁴/1.36)^0.12 | yes |
| Synthesis §2, F-02 (random pick) | 3nR ≈ 100 J mol⁻¹ K⁻¹; Slater–Pauling 3 µB | 99.8; 27 − 24 = 3 | 3 × 4 × 8.314; Zt − 24 | yes |

No number disagreed on recomputation.

## 3. Quotations

All 64 claim texts were compared mechanically with `paper_raw.txt` (61 exact). Checked by hand: F-08 is verbatim, split by the page break between pp. 9 and 10 ("Overall, the close agreement between experiment" / "and theory demonstrates that disorder plays a crucial role in determining the magnetic response of FeRuMnGe."), and its location "pp. 9–10" is right. D-12 is verbatim (line break after "Vogel–"; the symbols ∼ and − are as in the text). D-07 is verbatim across a page-number line; it is Supported, so it needed no further check.

All 56 other double-quoted passages in the scrutiny blocks, the methods file and the synthesis were matched against the paper text and the opened sources. One was not verbatim: synthesis §6 quoted the paper as "≃ 0.002 is consistent with cluster-glass systems"; the paper reads "≃ 0.002 is consistent with those reported for cluster-glass systems". Corrected. The other non-matches were the review's own reformulations in quotation marks (for example "glass-like slow dynamics below ≈ 73 K within a ferromagnetically ordered state"), the superscript lost in "10⁶ s" in the text extraction, and artefacts of two quotations on one line.

## 4. Consistency

Before the changes of this phase, the verdict, severity and confidence of every claim agreed between its scrutiny block, Appendix A of the synthesis and `claims.json` (64 rows compared). After the changes below, `claims.json` was rebuilt and the 64 rows compared again: no difference. The group summaries of B and G were updated to the new counts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-09 (Critical) | The ranking Si (ordered) → Ge (most disordered) follows AFM → FM, and the DFT shows disorder making Fe ferromagnetic (−0.07 → +2.1 µB), so experiment and theory agree. | yes, in G-09 points 1–4 and I-1: no disorder measure for any compound (p. 4), no Si or Ga calculations, a 2% lattice difference, and an ordered cell that is already FM-dominated | none | — |
| A-04 (Major) | (111) absent with (200) present is the textbook B2 signature, and the simulated 50% B2 pattern matches. | yes: Mn–Ge mixing changes I111/I200 only from 4.0 to 3.5 (recomputed), and ref. [12] shows the same XRD signature ("(111) is absent and the (200) peak is present") later rejected by neutron diffraction | none | — |
| B-09 (Major) | "Leading to competing couplings" describes the disordered state, which does have competing couplings. | yes: p. 4 says the ordered phase already "exhibit[s] competing ferromagnetic (FM) and antiferromagnetic (AFM) couplings", and the abstract and G-12 go on to attribute the competition to disorder | none | — |
| B-10 (Major) | The claim is only "consistent with the experimental observations", and the simulated 50% B2 pattern does match the XRD. | no: the block's own strongest reading grants this narrower statement but rated the claim Unsupported | verdict lowered (Unsupported → Partially Supported) | Fig. 1(a) lower inset and p. 4: the 50% simulation reproduces the absent (111). The XRD consistency stands; which cell underlies Figs. 2, 3 and 7(a), and its 5.77 µB/f.u. moment against the measured ≈ 1.6–1.8, are not consistent, so severity stays Major |
| C-08 (Major) | Spontaneous magnetization (Arrott intercepts), hysteresis and a sharp dM/dT minimum are the standard bulk evidence of ferromagnetic order; λ peaks are often missing in itinerant systems [12]. | yes: magnetization cannot separate long-range order from large FM clusters, and the paper's own SI says the transition "is not associated with long-range magnetic ordering"; confidence is already Medium | none | — |
| D-05, D-06 (Major) | Tg was fitted, and 71.7 K is only the extrapolation from Tf vs log ν. | yes: the reported zν′ and τ0 need Tg ≈ 72.4 K (recomputed), and τ0 spans 10⁻¹⁴–10⁻⁸ s over the plausible Tg range | none | — |
| D-08, D-09, D-10 (Major) | A labelling slip in Fig. 5(d); the fit is still a VF analysis. | yes: x + log10 ν is constant, so the abscissa is log10(ν0/ν) and T0 = 75 K > every Tf; the Tholence value 0.002 cannot be obtained from the paper's own T0 and Tf (recomputed) | none | — |
| D-11, D-12 (Major) | The usual set of ac tests (Mydosh S, Arrhenius failure, power law, VF, Tholence) and stretched relaxation is what ref. [12] and others use to classify cluster glasses. | yes: S is near canonical values, and the quantitative tests that separate cluster from canonical glasses are the mis-derived ones; no memory or aging test | none | — |
| E-01 (Major) | The measurement is an IRM decay, as the section says; the protocol sentence is a slip. | in part: the block lists a remanence decay as an alternative, but rates the finding Major | severity lowered (Major → Minor) | p. 9, "isothermal remanent magnetization (IRM) decay was measured at 10 K and 40 K", and Eq. (12) with a decaying term. In remanence no field acts, so the 10 Oe demagnetization limit does not apply, and 0.5–0.63 µB/f.u. is a plausible remanence beside Fig. 4's ≈ 1.6–1.8 µB/f.u. Correcting the sentence leaves E-03 to stand or fall on its own grounds, so every conclusion stands; the verdict stays Contradicted because the stated protocol does not match Fig. 6 |
| E-03 (Major) | Stretched exponentials with β ≈ 0.1–0.2 are the accepted signature of glassy relaxation [12, 34]. | yes: measured only below Tf in the FM state, with no control between Tf and TC and no aging, which leaves domain-wall viscosity open | none | — |
| F-03 (Major, headline) | Fig. 7 is mislabelled, and 1.64 µB/f.u. agrees with Fig. 4. | yes: Fig. 4 at 1 T already gives 1.79 µB/f.u., more than the stated 5 T value; the narrower ≈ 1.6–1.8 µB/f.u. is what is supported. A headline claim that holds only in narrower form is Major by the rubric | none | — |
| F-06, F-08 (Major) | Across the series, the most disordered compound (Ge) has the largest moment (1.64 vs 0.80 and 0.33 µB/f.u.), as the calculation predicts. | not directly. Answered here: the disorder ranking is unsupported (G-02), and Ga has 26 rather than 27 valence electrons, so the series moments are not a disorder series; within FeRuMnGe the measured moment is below both calculated values (2.96 and 5.77 µB/f.u.; Fig. 7(a), p. 9) | answered with evidence | — |
| F-09 (Major) | FM character is what the 50% calculation predicts. | yes: the ordered cell is FM too, and no energy of a disordered cell is given | none | — |
| G-02 (Major) | The ranking concerns B2-type order seen by XRD in each sample. The neutron result for FeRuMnGa says nothing about FeRuMnGe, whose disorder may also go beyond B2. | no: the contradiction assumed that FeRuMnGe's disorder is pure B2, which the review itself says XRD cannot establish (A-04) | verdict lowered (Contradicted → Unsupported); confidence raised (Medium → High) | p. 4: "the exact disorder fraction cannot be determined solely from conventional XRD measurements". The ranking is still not shown, since no disorder measure is given for any compound, so the severity stays Major (G-09 rests on it) |
| G-05 (Major) | The Fe moment and Fe–Fe coupling turn FM in the disordered DFT cell, matching FM in Ge. | yes: no Si or Ga calculation, no experiment resolves Fe–Fe exchange, and ref. [12] attributes the Ga glass to Mn–Mn exchange | none | — |
| G-10, G-11, G-12 (Major, headline) | As D-11 and C-08. | yes, as above; each is headline with a narrower form stated, so Major by the rubric | none | — |
| G-13 (Major) | As B-09. | yes, as B-09 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-10 rated Unsupported although its own strongest reading establishes a narrower statement | Partially Supported, Major, Medium; summary and basis updated | 03_scrutiny/group_B.md, 06_synthesis.md (Appendix A), claims.json | B-10 | yes |
| 2 | G-02 rated Contradicted on the assumption that FeRuMnGe's disorder is pure B2 | Unsupported, Major, High; I-1 and the Summary of the synthesis, G-09 point 1 and the methods Topic 8 assessment reworded | 03_scrutiny/group_G.md, 05_methods.md, 06_synthesis.md (§1, I-1, Appendix A), claims.json | G-02 (G-03, G-09 reworded only) | yes |
| 3 | E-01 rated Major although the paper's own description of the measurement answers its consequences | severity Minor; issue I-5 moved from Major to the minor points | 03_scrutiny/group_E.md, 06_synthesis.md (§3, §4, §7, §8, Appendix A), claims.json | E-01 | no (severity only) |
| 4 | C-008 and C-011 recorded as records only | abstracts reached; status confirmed, access abstract, quotes and URLs added; G-04 text and synthesis §6, Appendices B and C updated | citations.json, 03_scrutiny/group_B.md, 03_scrutiny/group_G.md, 05_methods.md, 06_synthesis.md | B-02, G-04 | no |
| 5 | Synthesis §6 quotation of the Tholence sentence not verbatim | quotation corrected | 06_synthesis.md | D-10 | no |
| 6 | `used_for` of C-009, C-010 and C-011 omitted the synthesis | "synthesis" added | citations.json | — | no |

Final sweep: no source was marked as an error, so no use of one remains. A search of every phase file found no remaining statement that C-008 or C-011 is record-only, and no remaining statement that ref. [12] contradicts the ranking outright.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-002 (ref. [9], FeRuMnSi): the statements about FeRuMnSi in G-01, G-02, G-05, G-06, G-09, F-04 and F-05 rest on the paper's Table I, not on the source; the claim that ref. [9] reports Fe–Fe AFM coupling (G-05) could not be checked.
- C-009 (ref. [55]) and C-010 (ref. [56]): cited only to record that they were not read (D-09, D-10). No verdict rests on them.
