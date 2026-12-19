# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by an agent that had the phase files and the paper but not the reasoning that produced them. Web access reached Crossref (record lookups) and one nature.com page; the publishers' own pages, PLOS, IUCr and BIPM were refused or not allowed by the network, and a keyword search of the arXiv API (Ce5CoGe2, RRh6Ge4, Ce5IrGe2) found no open copy of the cited papers (it returned only the pressure paper, the paper's ref. [13], which the review does not use).

## 1. Sources

Collected by searching phases 1 to 6 for `[n]`, `C-0nn`, DOIs and arXiv ids. The review uses outside sources in three ways: benchmark records for checklist items (C-001 to C-007), the paper's own references [14] to [25] used to judge cited statements (C-008 to C-019), and one record notice (C-020). `citations.json` now holds 20 entries: C-019 (the paper's ref. [25]) and C-020 (the Publisher's Note on ref. [4]) were added in this phase because phases 1 and 4 to 6 mention them but they had no entry. The paper's background references [1] to [13] are not in `citations.json`; nothing in the review rests on them, and the Phase 1 statement that all of refs 1 to 24 matched was reworded to say that only [14] to [24] are recorded (Phase 1 file, synthesis section 6).

Record lookup (`verify_citations.py`): 19 matches, 1 without identifier (C-019). I also compared authors, venue, volume, pages and year of every record with the reference as written in `citations.json`, through Crossref (C-001 to C-020 except C-019): all agree (for example C-011 J. Alloys Compd. 775, 524-532 (2019); C-009 Phys. Rev. B 113, 134431 (2026); C-006 Sci. Data 3, 160018 (2016)).

No source is marked as an error. Every source except C-006 could not be opened beyond its record, so each is listed below as "could not open".

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Aharoni 1998, demagnetizing factors | metadata | could not open | | stays unverified; benchmark for P-24 only; D-07 rests on the calculation in section 2, not on the paper |
| C-002 | Lashley 2003, PPMS heat capacity | metadata | could not open | | stays unverified; benchmark for P-26; B-05, B-09 rest on the paper's figures |
| C-003 | Sheldrick 2015, SHELXL | metadata | could not open | | stays unverified; benchmark for P-28 only |
| C-004 | Newbury and Ritchie 2013, SEM/EDS | metadata | could not open | | stays unverified; benchmark for P-29 only |
| C-005 | JCGM 100:2008 | metadata | could not open | | stays unverified; benchmark for P-3 to P-5 only |
| C-007 | Ioannidis 2005 | metadata | could not open | | stays unverified; benchmark for P-12 only (Crossref lists a correction, not a retraction) |
| C-008 | Su et al. 2024, paper's [14] | metadata | could not open | | stays unverified; only its title (cluster-glass behaviour in Ce5CoGe2) is used, as an alternative to be tested in D-08; marked as such |
| C-009 | Wu et al. 2026, paper's [16] | metadata | could not open | | stays unverified; F-01 is Supported at Low confidence on the title only |
| C-010 | Sologub et al. 2000, paper's [17] | metadata | could not open | | stays unverified; F-02 is Cannot Evaluate |
| C-011 | Skornia et al. 2019, paper's [18] | metadata | could not open | | stays unverified; C-01 rests on the paper's own figures |
| C-012 | Skornia et al. 2017, paper's [19] | metadata | could not open | | stays unverified; F-03 Cannot Evaluate; D-08 wording changed (see 6) so it no longer counts [19] as support |
| C-013 | Skornia et al. 2018, paper's [20] | metadata | could not open | | as C-012 |
| C-014 | Chen et al. 2023, paper's [24] | metadata | could not open | | stays unverified; its title supports plateaus in TbRh6Ge4 only (F-04, Low) |
| C-015 | Aasland et al. 1997, paper's [23] | metadata | could not open | | stays unverified; F-04 wording changed (see 6) so recall is not counted |
| C-016 | Fisk et al. 1991, paper's [21] | metadata | could not open | | stays unverified; E-03 wording changed (see 6) |
| C-017 | Zhang et al. 2024, paper's [22] | metadata | could not open | | as C-016 |
| C-018 | Pikul et al. 2014, paper's [15] | metadata | could not open | | stays unverified; C-07, C-08 rest on the paper's own figures |
| C-019 | Zhang et al. 2025, paper's [25] | none | could not open | | no Crossref record found by bibliographic query (Phase 1 and again here); stays unverified; F-04 does not rest on it |
| C-020 | Publisher's Note on the paper's [4] | metadata | could not open | | record notice only; no finding rests on it |

Valid (opened, supports the statement it is cited for): C-006 (1 source). I opened the nature.com article page again in this phase; the page text contains the quoted sentence ("The intent is that these may act as a guideline for those wishing to enhance the reusability of their data holdings."), which is the use the review makes of it (a data-availability benchmark for P-1).

No source is used for a statement it does not support: the Major finding I-1 (D-08, D-02) rests on the paper's Figs. 2(d), 3(c), 3(f), 4, 6 and on the calculations in section 2, and cites no outside source for its verdict. Two places came close, and were reworded (section 6): D-08 said that [19] and [20] "report ferrimagnetism" (their titles do not say so); E-03 called the analogy to [21] and [22] "reasonable" without having opened them. F-04 mentioned the Ca3Co2O6 plateau as "known from the field", which is recall; the phrase was removed. No Contradicted verdict and no Critical severity exists, so none rests on an unverified source. The statements that do rest on unopened sources (B-02, E-03, F-01 to F-04) are Supported at Low confidence or Cannot Evaluate and are marked as such in the synthesis.

## 2. Numbers

Method: values read off enlarged panels were re-read in this phase by locating the axis spines and ticks in the image file and converting pixel positions (not by eye); conversions were done in a script and are written out here. Stated reading uncertainties are those of the review (±0.2 on χ, ±0.02 μB/Ce on M, ±0.01 T on field).

Values the Major finding (I-1) rests on:

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: Fig. 2(d) Ir FC χ at 2 K, 0.05 T (re-read) | about 2.0 emu/(mol Oe) | 2.01 to 2.02 | pixel reading at T = 1.9 to 2.0 K on the enlarged panel (ticks 0 at y=1169, 15 at y=172) | yes, within ±0.2 |
| same, ZFC | about 0.6 | 0.62 to 0.64 | same column | yes |
| Fig. 3(c) Ir H ∥ a FC at 2 K, 0.1 T (re-read) | about 6.5 | 6.65 | log axis, decades at y=153 (10), 542 (1); curve at y=222 gives 10^(1-(222-153)/389) = 6.65 | yes, within ±0.2 to 0.3 |
| same, ZFC | about 0.5 | 0.52 | same | yes |
| Fig. 3(f) remanent moment, 1.8 K | 0.27 ± 0.02 μB/Ce | +0.272 and -0.272 | curve at H = 0, y0 = 694.2, 453.2 px per μB | yes |
| Fig. 3(f) plateau between MM2 and MM3; step top; 3 T | 0.41; 1.13; 1.17 | 0.413; 1.128; 1.169 (rising about 0.018 per T above 1 T) | same calibration, H = 0.5, 0.8, 2.9 T | yes |
| Fig. 3(f) MM3 hysteresis (D-04) | about 0.27 T | 0.667 down, 0.954 up: 0.29 T | crossing of M = 0.8 | yes (within ±0.02) |
| FC 0.05 T in μB/Ce | about 0.04 | 0.036 | M = 2.0 × 500 Oe = 1000 emu/mol = 1000/5585 = 0.179 μB per f.u.; / 5 Ce = 0.036 | yes (rounded) |
| FC 0.1 T | about 0.23 | 0.233 (0.238 with 6.65) | 6.5 × 1000 = 6500 emu/mol = 1.164 μB per f.u.; / 5 = 0.233 | yes |
| ZFC 0.1 T | about 0.02 | 0.018 | 0.5 × 1000 / 5585 / 5 | yes |
| ZFC 0.05 T (not stated before) | none | 0.011 | 0.6 × 500 / 5585 / 5 | new value, added |
| FC(0.1 T)/FC(0.05 T) | 6.5 whatever the normalisation | 6.5 (χ ratio 3.25) | (6.5 × 1000) / (2.0 × 500) | yes; the "6.5" is a ratio of moments, not of χ |
| FC/ZFC at 0.1 T (Topic 1) | about 13 | 13 | 6.5 / 0.5 | yes |
| D-02, I-1, synthesis summary: "a moment 6 to 13 times smaller" than the 0.27 remanence for the FC and ZFC curves at 0.05 and 0.1 T | 6 to 13 | FC 0.05 T: 7.5 (6.9 to 8.4 with ±0.2); ZFC 0.1 T: 15 (11 to 25); ZFC 0.05 T: 25; **FC 0.1 T: 1.2** | 0.27 / 0.036, 0.27 / 0.018, 0.27 / 0.011, 0.27 / 0.233 | **no.** The statement left out the FC curve at 0.1 T, which is within about 15% of the remanence, and the ZFC range was rounded. Corrected everywhere (section 6) |
| χ per formula unit assumption | the only reading consistent with Fig. 3(f) | if χ were per mol Ce, FC at 0.1 T = 1.16 μB/Ce | 6500/5585 | yes: that exceeds the 0.27 μB/Ce plateau and nears Ms, impossible at 0.1 T in Fig. 3(f) |
| D-05, D-03: plateau / Ms | 0.22 (Ms = 1.23), 0.23 (1.17), 0.24 (1.13); 0.33 for the second | 0.220, 0.231, 0.239; 0.333 (0.350, 0.363) | 0.27 / 1.23, 0.27 / 1.17, 0.27 / 1.13; 0.41 / 1.23 | yes |
| D-05: 1/5 and 1/3 of Ms; deviations | 0.246 or 0.226; "10 to 20%" and "0 to 9%" | 1.23/5 = 0.246, 1.13/5 = 0.226; 0.27/0.246 = +9.8%, 0.27/0.226 = +19.5%; 0.41/0.410 = 0%, 0.41/0.377 = +8.8% | as shown | yes |
| D-05: ratio of plateaus | 1.5 against 5/3 | 0.41/0.27 = 1.52; 5/3 = 1.67 | | yes |
| D-07: Fig. 6 MM1 points (re-read, pixel centres of the blue squares; 0 T at x=330, 1 T at x=2170; 2 K at y=1963, 160.5 px per K) | 0.05 (11 K), 0.07 (10), 0.08 (7 to 9), 0.075 (6), 0.06 (5), 0.04 (4.3), 0.02 (3.8) | 0.050, 0.067, 0.078 (9 K) / 0.083 (8) / 0.082 (7), 0.075, 0.059, 0.039, 0.017 | | yes, within ±0.01 T |
| D-07: 4πM for 0.27 μB/Ce | 0.071 T (M about 57 emu/cm³) | 0.0714 T (M = 56.8 emu/cm³) | M = 20 × 0.27 × 9.274e-21 emu / 8.8138e-22 cm³ = 56.8; 4π × 56.8 = 714 G | yes (20 Ce per cell: sites 4c, 4c, 8d, 4c in Table II) |
| D-07: N·4πM, N = 0.2 to 0.8 | 0.014 to 0.057 T | 0.0143 to 0.0571 T | 0.2 × 0.0714 and 0.8 × 0.0714 | yes |
| Topic 2: same at 1.13 μB/Ce | 0.06 to 0.24 T | 0.060 to 0.239 T | 4πM = 0.299 T; × 0.2 and × 0.8 | yes |

Five other derived values chosen at random (seeded random draw, seed 2609, from nine candidate derived numbers in the review: A-03 volumes, B-09 γ0, B-09 θD, E-07 Zeeman/Schottky, E-01 Curie-Weiss, C-04 μeff, F-05 sublattice sum, Topic 2 molar volume, B-05 shift; drawn: A-03, Topic 2, E-01, E-07, C-04):

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03: V = abc for Co, Rh, Ir | 859.10, 876.66, 881.38 Å³ | 859.10, 876.66, 881.38 | 12.2684 × 8.8466 × 7.9155 and the other two | yes |
| A-03: smallest step, b from Rh to Ir | +0.0017 Å, about 6σ | 0.0017 Å; 6.0σ | 8.9294 - 8.9277; combined uncertainty √(0.0002² + 0.0002²) = 0.00028 | yes |
| A-03: volume changes | +2.04%, +0.54% | 2.04%, 0.54% | 876.66/859.10 - 1; 881.38/876.66 - 1 | yes |
| Topic 2: molar volume of Ce5RhGe2 | 132.7 cm³ per f.u. | 132.0 | 876.66e-24 cm³ × 6.02214e23 / 4 | **no (0.5% high).** Corrected to 132.0 |
| Topic 2: χ_max = V_m/(4πN) | 13.2 (N = 0.8), 21.1 (N = 0.5) | 13.1, 21.0 | 132.0/(4π × 0.8), 132.0/(4π × 0.5) | after the molar-volume correction, yes; corrected |
| Topic 2: N for 13 to 15 emu/(mol Oe) | 0.7 to 0.8 | 0.81 to 0.70 | 132.0/(4π × 13), 132.0/(4π × 15) | yes |
| E-01: Curie-Weiss χ at 12.7 K | C = 4.1 emu K/mol f.u.; χ about 8 | C = 5 × 2.56²/8 = 4.10; χ = 4.10/(12.7 - 12.20) = 8.2 | | yes |
| E-01: AFM-like estimate | about 0.17, "some 60 times below" the 10.8 peak | 0.16; 10.8/0.16 = 67 | 4.10/(12.7 + 12.7) | small difference (rounding): corrected to 0.16 and about 65 times; no verdict effect |
| E-07: Zeeman splitting at 0.4 T | 0.66 K (m = 1.23), 1.15 K (m = 2.14) | 0.66, 1.15 | 2 m B × 0.6717 K/T | yes |
| E-07: Schottky maximum | about 0.3 to 0.5 K | 0.28 to 0.48 K | 0.42 × Δ | yes |
| E-07: field for a maximum at 12 to 13 K | Δ about 29 K; B about 10 T to 17 T; 25 to 40 times 0.2 to 0.4 T | Δ = 12.5/0.42 = 29.8 K; B = 10.4 T (m = 2.14) to 18.0 T (m = 1.23); 26 to 45 times 0.4 T | Δ/(2 m × 0.6717) | **slightly no** (17 → 18 T, 40 → 45); corrected; the conclusion (applied-field splitting about 30 times too small) is unchanged |
| C-04: free-ion μeff and deviations | 2.54 μB; -15% to +13% | g_J √(J(J+1)) = (6/7)√(2.5 × 3.5) = 2.535; 2.16 → -14.8%, 2.87 → +13.2% | | yes |

The Major finding does not rest on an outside source; its quantities are the figure readings and conversions above.

Re-look at the enlarged panels for the values the Major finding rests on: Fig. 2(d) FC/ZFC at 2 K at 0.05 T (2.0 and 0.6 to 0.65): agree. Fig. 3(c) FC/ZFC at 2 K at 0.1 T (6.5 to 6.8 and 0.5): agree. Fig. 3(f) remanent moment (0.27) and plateau (0.41): agree. Fig. 6 MM1 points: agree within ±0.01 T. I also looked at the 0 T curve of Fig. 5(c): below 6 K it shows a weak broad hump near 3 to 4 K and no sharp feature (arbitrary units), which agrees with the review's "no resolved anomaly" and is now worded as a weak broad hump.

## 3. Quotations

`build_claims.py` matched claim texts against `paper_raw.txt`: 24 exact, 24 as words only (numbers and symbols ignored), 10 not found, of 58. I then repeated the match with whitespace, line-end hyphens and minus signs normalised: all 58 match except four (B-02, B-07, C-05, F-06), which I located by hand in the paper text: B-02 and C-05 and F-06 are split by a page break (figure caption, table, page number) and B-07 by the column interleave ("Ce5 CoGe2" appears a column earlier).

The 10 not found by the script, each checked by hand against the paper text and found there, differing only in the way the extraction handles text: A-02 ("P nma" spaced), A-05 ("singlecrystalline" after a line-end hyphen, subscript spaces), B-02, B-07, C-05, C-06 (subscript spaces "Ce5 M Ge2"), E-03 ("fieldinduced"), F-03 ("fieldinduced"), F-06, F-07. None belongs to the Major finding. The claims of the Major finding (D-08, D-11 as words-only; D-02 exact) were compared by hand: D-08 "establishing that Ce5IrGe2 exhibits a ferrimagnetic ground state at the lowest measured temperatures" is in the abstract, p. 1; D-11 is in the paragraph before Fig. 5, p. 5; D-02 is on p. 4. The 24 words-only claims have their numbers (for example 5:1:2, 11.5 K, 0.36 T, 0.7 T, 3.8 K, Ms/5) in the paper text.

Quotations in the review files: every double-quoted string in phases 0 to 6 was searched in the paper text. Not verbatim and corrected: "about 11.5 K" (synthesis; the paper says "approximately 11.5 K"); "transition below about 3.8 K" (synthesis; the paper says "below around 3.8 K"); "in the paramagnetic regime" (phase 0 and Topic 3; the paper says "paramagnetic-regime data"); "no significant deficiency" (A-01; the paper says "no significant elemental deficiency"); "at about" (B-03; not a quotation from the paper, quotation marks removed). Other quoted strings are the review's own wording or labels, rubric terms, or record titles ("Could not access", "a crossover", the Publisher's Note title). The phrases the Major finding quotes ("FIM-like", "remains to be determined", "will be crucial", "establishes a FIM-like ground state", "could also signal a coexistence between the AFM phase and low-temperature FIM across this range", "approximately 4 K") are verbatim and correctly located (pp. 5 to 7). One quotation split across a page break ("significantly alters the balance of competing magnetic interactions", p. 6 to 7) was found by hand.

## 4. Consistency

Compared by script for all 58 claims: verdict, severity, confidence, tier and headline flag in the scrutiny block, in the Appendix A table of the synthesis, and in `claims.json` (built from the registry and the blocks by `build_claims.py`). Before the corrections of this phase: no difference. After them: no difference (D-02 and D-08 confidence now Medium, D-11 severity now Minor, in all three places). The headline-claim table in section 9 of the synthesis lists the same seven headline claims as the registry. Counts after rebuilding: 37 Supported, 17 Partially Supported, 2 Unsupported, 2 Cannot Evaluate; severities 18 Minor, 2 Major, 1 Cosmetic.

## 5. Defence pass

Only I-1 is Major; there is no Critical finding and no Contradicted verdict.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 (headline: "establishing ... a ferrimagnetic ground state") | The loop at 1.8 to 2.8 K switches directly between +0.27 and -0.27 μB/Ce with no M ≈ 0 segment (Fig. 3f, Fig. 4), MM1 runs to zero field (Fig. 6), field cooling in 0.1 T gives 0.23 μB/Ce, close to the remanence (Fig. 3c), the ZFC suppression is ordinary for a ferrimagnet with a 0.15 T coercive field and is also seen in the paper's own ferromagnetic Co crystal (Fig. 2d), and the body says "FIM-like" and says the structure "remains to be determined" (p. 7). | partly: the review answered a different reply (fields comparable to MM1) and treated the ZFC/FC values as evidence against a magnetised state, and omitted that FC at 0.1 T equals about 0.86 of the remanence. | answered with evidence, text corrected: ZFC and 0.05 T FC values are no longer used as evidence against a magnetised ground state; the remaining basis is the missing virgin curve and ZFC remanence, one-branch Fig. 6, the p. 5 coexistence caution, and no probe that separates a ferrimagnet from the alternatives. Verdict (Partially Supported) and severity (Major) kept; confidence lowered High → Medium. | Severity kept, so no lowering passage is needed. The kept Major rests on this: the abstract (p. 1) says "establishing that Ce5IrGe2 exhibits a ferrimagnetic ground state", the Summary (p. 7) "establishes a FIM-like ground state", while p. 5 says the reduced loop "could also signal a coexistence between the AFM phase and low-temperature FIM" and p. 7 that the structure "remains to be determined". On the rubric tests: the headline claim must be narrowed (to a FIM-like, remanent, field-trained or pinned-domain state of undetermined type) and survives in that form, so Major, not Critical; the paper's body hedges are a stated limitation, but the abstract's unqualified "establishing" goes on to ignore it, so the "at most Minor" rule does not apply. |
| D-02 ("the magnetic ground state at 1.8 K possesses a finite magnetization") | The loop at 1.8 K is open with a 0.27 μB/Ce remanence at either sign, which is a finite magnetization at zero field at the lowest temperature; FC at 0.1 T gives the same moment; ZFC < FC is normal (Co, Fig. 2d). | no: same gap as D-08 | text corrected as above; Partially Supported and Major kept, confidence High → Medium (a judgement experts may weigh differently: pinned-domain ferrimagnet against field-trained metastable state; the figures cannot separate them) | Rubric test: if the history dependence is real, the "ground state" conclusion must be narrowed to "finite remanent moment after field exposure or after field cooling at 0.1 T" and survives, so Major, conditional on the finding. No lowering. |
| D-11 ("transitions into a FIM-like ground state below around 3.8 K") | The paper already says the 3.8 to 8 K reduced loop may be AFM/FIM coexistence, gives "approximately 4 K", and hedges with "appears" and "around"; 3.8 K is where MM1 reaches zero field in Fig. 6. | yes: the review's own point is that 3.8 K is a loop-opening temperature, not a zero-field transition, which the paper's wording already allows | **severity lowered Major → Minor** (verdict Partially Supported and confidence Medium kept). Corrected in the D-11 block, the synthesis (I-1 heading, text, Minor list, Appendix A) and `claims.json` | p. 5, the sentences after "ground state below around 3.8 K with a Ms/5 magnetization": "Note that a greatly reduced hysteresis loop about zero-field can still be detected between 3.8 K and 8 K. While this could evidence an additional magnetic phase with a small magnetization, it could also signal a coexistence between the AFM phase and low-temperature FIM across this range." and p. 6, "Below approximately 4 K, the system enters a FIM ground state". The claim stands as a crossover description; what remains is a caveat (no zero-field anomaly in ρ or C resolves a transition), so every conclusion stands as written: Minor. |

I did not raise any severity. Other non-Major verdicts were not re-opened except where a number changed (none changed a verdict).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "6 to 13 times smaller" for FC and ZFC at 0.05 and 0.1 T left out that FC at 0.1 T is 0.23 μB/Ce (1.2 times below the remanence); the ZFC ratios were rounded | Restated as "7 to 25 times for the ZFC curves and the 0.05 T FC curve; FC at 0.1 T gives 0.23"; ZFC 0.05 T (0.011) added | 06_synthesis (summary, I-1 (a)), 03_scrutiny/group_D (D-02 evidence and summary, D-08), 05_methods (Topic 1), claims.json | D-02, D-08 | no |
| 2 | ZFC and 0.05 T FC values were used as if they showed a non-magnetised zero-field state; the paper's own Co crystal shows ZFC suppression too, and a pinned-domain ferrimagnet gives the same pattern | Two readings stated; ZFC/FC called non-discriminating; remaining basis named; authors' reply and the answer rewritten | 06_synthesis (I-1), group_D (D-02, D-08) | D-02, D-08 | no; confidence High → Medium for both (all three places) |
| 3 | D-11 rated Major although the paper's p. 5 and p. 6 wording already allows the crossover reading | Severity Major → Minor; I-1 now covers D-08 and D-02; D-11 added to the Minor list | group_D (D-11), 06_synthesis (heading, I-1, Minor list, Appendix A), claims.json | D-11 | severity lowered (see section 5) |
| 4 | C/T at 0 T near 4 K described as "a weak plateau" | "a weak broad hump near 3.5 K" (re-read of Fig. 5(c)) | group_D (D-08, D-11), 06_synthesis | D-08, D-11 | no |
| 5 | Molar volume 132.7 cm³ and χ_max 13.2, 21.1 | 132.0, 13.1, 21.0 | 05_methods (Topic 2) | none | no |
| 6 | E-01: 0.17 and "60 times"; E-07: 17 T and 25 to 40 times | 0.16 and about 65 times; 18 T and 26 to 45 times 0.4 T | group_E | E-01, E-07 | no |
| 7 | Phrases quoted as if from the paper, not verbatim (section 3) | Quotations made verbatim or quotation marks removed | 06_synthesis, 05_methods, 00_extraction, group_A, group_B | A-01, B-03, C-01, D-11 (wording only) | no |
| 8 | D-08 said [19] and [20] "report ferrimagnetism"; E-03 called the analogy to [21], [22] reasonable; F-04 used recall for Ca3Co2O6 | Reworded so that unopened sources are context only and not counted as support | group_D (D-08), group_E (E-03), group_F (F-04) | D-08, E-03, F-04 | no |
| 9 | Ref. [25] and the Publisher's Note on [4] had no entry in citations.json; the synthesis said [14] to [25] were matched and that all of refs 1 to 24 matched | C-019 and C-020 added; statements limited to [14] to [24]; [1] to [13] stated as not entered; notes added on the addendum (C-006) and correction (C-007) | citations.json, 06_synthesis (opening paragraph, section 6, Appendix B and C), 01_checklist_and_references (Part B), group_F (F-04) | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), no remaining "6 to 13", no "132.7", and no remaining statement that [19], [20], [21] or [22] support a finding.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 to C-005 and C-007 (checklist benchmarks; no finding rests on them); C-008 to C-019 (the paper's refs. [14] to [25]; they bear on B-02, C-07, C-08, C-12, E-03, F-01 to F-05, which are judged on the paper's own evidence and are Supported at Low confidence, Unsupported or Cannot Evaluate as marked, and on the alternatives named in D-08); C-020 (record notice). Only C-006 is confirmed. The Major finding I-1 (D-08, D-02) rests on the paper's own figures and on the calculations in section 2.
