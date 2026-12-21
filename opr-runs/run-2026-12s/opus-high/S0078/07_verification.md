# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them)
Web access: yes (arXiv and api.crossref.org reachable; Wiley, IEEE Xplore and ScienceDirect hosts not reachable)

## 1. Sources

Every outside source cited in phases 1–6 was collected by searching the phase files: seven sources, C-001 to C-007. `verify_citations.py` on `citations.json`: 7 records match (C-003 title compared by hand; it differs only in subscript markup). Records for C-005, C-006 and C-007 were also confirmed by Crossref search. No notices of correction or retraction were found.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Yarragolla et al., arXiv:2609.10799 [32] | full_text | error | unsupported (one phrase only) | patched in place: "chosen within physically reasonable ranges" is said in the source (Sec. 3) of the Schottky barrier heights, not of all parameter sets; A-04, synthesis I-1 and `ref_32.md` now quote "one representative simulation obtained using a physically plausible parameter set" (Sec. 8) and attribute the phrase to the barrier heights. Every other use was checked against the full text and holds: Table 2 and Table S3 values, the n_Cu assumption, the V_O ranges "chosen to represent…" with ref. [34] = this paper (Sec. 8). No verdict changes |
| C-005 | Kohonen, Proc. IEEE 78, 1464 (1990) | metadata | could not open | — | stays unverified; A-05 rests on the paper's own p. 22, not on it |
| C-007 | Berg & Nyberg, Thin Solid Films 476, 215 (2005) [14] | metadata | could not open | — | stays unverified; background only in D-03 and P-27 |

Valid: C-002, C-003, C-004 (abstracts in their Crossref records, re-read; the recorded quotations are verbatim and support the statements attached to them), C-006 (abstract read for the first time in this phase; it supports checklist item P-25, so it is now confirmed instead of unverified). That is 4 sources.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 (Minor; synthesis §4) | n_Cu(0.030) = 0.139; mean error 12 % | 0.139; 12.3 % | 0.50[1 − exp(−32.7 × 0.010)]; errors 74, 4.2, 7.4, 0, 0, 0, 0 % over the 7 points | yes |
| C-04 | 4.1 % with n_min = 0.0235 | 4.1 % | same with n_min = 0.0235: 0.096, 0.290, 0.421 | yes |
| C-08 (basis of D-09, Major) | 0.84 arithmetic, 0.12 geometric (125 W/50 s, centre) | 0.836, 0.123 | Σ Y_c n_c and exp Σ Y_c ln n_c with Y = 0.27, 0.34, 0.12, 0.03, 0.09, 0.06, 0.09 and n = 0.03…6 nm⁻³ | yes |
| D-09 (Major), synthesis I-3 | MD n_VO ×1.25 (Γ = 1) and ×1.7–1.9 (Γ = 0.1), x 1.7 → 1.25; reconstructed ×8.5 and ×3 | ×1.24, ×1.8; ×8.5, ×3.1 | Fig. 8a re-read in this phase by colour-bar matching on a 300-dpi render (0.71 → 0.88; 0.39 → 0.71 nm⁻³); 1.1/0.13; 2.6/0.84 | yes |
| D-05 (Fig. 8a) | DB/NBO/V_O ratios ≈ 4.0 and 3.5 at Γ = 1, x = 1.7 | 4.0 and 3.4 | 9.6/2.4, 2.4/0.71 from the same colour-bar reading | yes |
| D-10 (Contradicted) | plasma mean Ar+ energy 15–28 eV, below 35 eV | ≈ 26–27 eV centre, ≈ 28.5 eV at 10–20 mm, 14–19 eV at the edge | Fig. 7c re-read from a 300-dpi render; text p. 12 "25 − 27 eV", edge "up to 17 eV"; SI p. 4 bulk potential "up to approximately 30 V" | yes |
| E-04 (Major) | O− ≈ 100 eV, "about three times the Ar+ energy" | ≈ 4× | 110 eV / 25–28 eV = 3.9–4.4 | no: corrected to "about four times" |
| E-03, B-01, I-2 (Fig. 9) | r 15 %, t 6 %, P 5.5 %, A_device 0.8 %; lead ≈ 2.5× | as stated; 15/6 = 2.5 | Fig. 9 re-read from a 300-dpi render | yes; but the bars are ± RMS across clusters and overlap (r 7–23 %, t 2–10 %), so E-03's "larger than the cluster-to-cluster spread would blur" was corrected |
| E-05 (Major) | 25× area cuts spread ≈ 5× | 5× | √(2500/100) | yes |
| B-08 (Major) | device coverage ≲ 37 mm | octagonal coverage to |x|, |y| ≈ 37 mm | Fig. S2 (SI p. 3) re-read from a 300-dpi render | yes |
| A-07 (random) | 5√50,000 ≈ 1118 | 1118.0 | | yes |
| D-02 (random) | 0.055 nm/s; 1.8–8 nm | 0.055; 1.75–7.9 nm | 1.2 × 10¹⁸ / 2.2 × 10²⁸ m/s × 32 s and × 145 s | yes |
| D-08 (random) | 2.24 g cm⁻³; −685 MPa | 2.235; −684.7 | (1150 × 28.086 + 2300 × 15.999) u × 1.6605 × 10⁻²⁴ g / 51.33 × 10⁻²¹ cm³; −456.45 × 1.5 | yes |
| E-06 (random) | 2.0–2.7 orders | 2.0, 2.7 | log10(10 µm/100 nm), log10(50 µm/100 nm) | yes |
| C-11 (random) | 125 W edge ≈ 2× the 200 W edge | 1.9 | 1.1/0.58 | yes |

## 3. Quotations

All 47 claim texts were matched against `paper.txt` by `build_claims.py`: 37 exact, 3 as words only (A-04, C-09, D-10: symbols and numbers), 7 not found. The 7 were checked by hand. E-04 (Major, headline) is verbatim at p. 18 ("…through plasma-induced gradients in SiOx stoichiometry and the ion-to-deposited-particle ratio", hyphenated across a line break). A-07 (√ lost in extraction), B-06 (page break), C-04 (sub- and superscripts), C-08 (line break), D-05 (page break) and E-10 are verbatim. D-10's 35 eV is verbatim at pp. 28–29. Paper quotations inside the Critical and Major blocks were checked by search, with their page: p. 8 "Transition zones…mixed electrical characteristics"; p. 9 "the principal defect state coordinate"; p. 12 flux competition; p. 13 "approximately one order of magnitude"; p. 17 "a defect-enabled but self-limiting redistribution process"; p. 18 "weak dependence on device area"; p. 20 "depending on device behavior"; p. 22 "guided by feature engineering"; p. 23 "sampled highly non-uniformly"; p. 24 "while marginalizing over all remaining dimensions"; p. 25 "poisoned-mode process window"; pp. 25–26 "intentionally represents…structural descriptors"; p. 26 "effective latent descriptors…rather than direct physical concentrations"; SI p. 3 "technically redundant"; SI p. 4 self-bias and bulk potential; SI p. 10 "166.56 %". All are verbatim and correctly located. Quotations from C-001 were checked against `r32.txt`, and those from C-002, C-003, C-004 and C-006 against the Crossref abstracts. The only mis-scoped quotation is the C-001 phrase in section 1.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`, before and after the corrections. Before the corrections, the blocks, the Appendix A table and `claims.json` agreed for all 47 claims. After the corrections (section 6), the blocks, Appendix A, the section 3–4 issue lists and `claims.json` agree. No headline claim changed, so section 9 is unchanged.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (Critical) | Fig. 6a is the Cu density "required by" the CIC simulations (caption); [31] shows Cu-pancake redistribution directly; p. 17 only says "suggests" | yes: [32] states the n_Cu saturation is an assumption (Sec. 8); the abstract of [31] links Cu morphology to annealing, not to V_O; the abstract states "strongly coupled" without hedging | none; re-rated Critical on the headline rule (no narrower form about Cu redistribution stands); basis Fig. 6a, p. 9 and C-001 (full text) | — |
| A-05 | Intermediate shapes are shown in the transition zones (p. 8, Fig. 4a) | yes: SOM neighbourhood interpolation (p. 22); no hit map | none (Major: headline, narrower form stands) | — |
| B-04 | Fig. S2 shows regimes interleaved from one device to the next, which smooth thickness or Cu-loading gradients (the review's main alternative, C-003) cannot produce | no | severity lowered Major → Minor; argument repaired | Fig. S2, SI p. 3, panels a, b, d, e: neighbouring devices, which share every smooth and wafer-level variable, fall in different regimes, so "a substantial stochastic contribution" holds in the sense of variation not set by process variables. Only its intrinsic origin (versus protocol or label noise) is untested, which is a caveat |
| B-07 | Same interleaving: no process condition, recorded or not, fixes an individual state | no | severity lowered Major → Minor | Fig. S2, SI p. 3: the first half of the claim holds as written. "Govern the occupation" holds as an association (Fig. 5), and the share of unrecorded wafer-level variables (Fig. S2a vs S2c) is a caveat |
| B-08 | The ratio of two KDEs with one kernel cancels the sampling density exactly, as the first sentence says | partly: the block conceded it, but the verdict did not reflect it | verdict changed Unsupported → Partially Supported; severity stays Major | p. 23: the first sentence holds by construction. The second ("limited primarily to local resolution accuracy") is not shown, because confounding along the optimization path (p. 23), sparse support (Fig. S2) and the outcome-dependent U_sweep (p. 20) remain, and the P and t attributions rest on them |
| C-01 | p. 25 says the sets are "physically plausible parameter sets that reproduce" the responses, so the method is disclosed | yes: the abstract still says "inverse modeling identifies"; no objective, fit or uniqueness test | none | — |
| C-03 | The co-variation follows experiment: Cu-PCs form after annealing ([32] Sec. 8, citing [33]) | yes: that is morphology versus anneal, not V_O; saturation is "the assumption" | none | — |
| C-05, C-07 | p. 26 states the descriptors are effective, not physical concentrations | yes: the limitation is stated, but the abstract claims identification of disorder and topology and a link to hidden material properties | none (headline, narrower form stands) | — |
| D-03 | Γ_Si was taken from measured growth rates (p. 13) | yes: that fixes the MD flux ratio, not the plasma model's x, which depends on the Si/O flux balance (p. 12) | none | — |
| D-09, E-01, E-09 | The forward and reverse results agree in direction | yes: size (<2× vs 3–8×), the single plasma condition and the energy mismatch | none | — |
| E-02 | Fig. S2 interleaving shows non-deterministic outcomes directly | partly (the first half); the cascade stages are untested | answered with evidence: the block and I-2 now concede the first half; Major kept for the "probabilistic cascade" half | — |
| E-04 | O2 insensitivity is expected in a poisoned-mode window (p. 25) | yes: the 5 % simulation gives sub-stoichiometric x with a partly unpoisoned racetrack (p. 12) | none (O− energy ratio corrected, section 2) | — |
| E-05 | The abstract says "argued" | yes: the conclusion (p. 18) states integration across heterogeneous states as fact; the 1/√N argument and the weak area dependence | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 phrase "chosen within physically reasonable ranges" applied to all parameter sets; the source says it of the barrier heights | Quote the source's "physically plausible parameter set" and attribute the phrase to the barrier heights | group_A.md, ref_32.md, 06_synthesis.md (I-1), citations.json | A-04, C-01 (I-1) | no |
| 2 | E-04: O− at ≈ 100 eV called "about three times" the Ar+ energy | "about four times the 25–28 eV mean Ar+ energy" | group_E.md | E-04 | no |
| 3 | E-03: the Fig. 9 lead called larger than the cluster spread; the ± RMS bars overlap | States that the lead holds for the cluster mean | group_E.md, group_B.md (B-01 bar wording) | E-03, B-01 | no |
| 4 | B-04 Major: the alternative of smooth thickness gradients does not explain device-scale interleaving | Evidence added; severity Major → Minor | group_B.md, 06_synthesis.md (§2, I-2, §4, App. A), claims.json | B-04 | severity only |
| 5 | B-07 Major: same | Severity Major → Minor | same | B-07 | severity only |
| 6 | B-08 Unsupported although its first sentence holds by construction | Verdict → Partially Supported; Major kept | group_B.md, 06_synthesis.md (I-2, App. A), claims.json | B-08 | yes |
| 7 | E-02 text treated non-determinism as unseparated from unrecorded variables | First half conceded on Fig. S2; Major kept for the cascade | group_E.md, 06_synthesis.md (I-2) | E-02 | no |
| 8 | C-006 recorded as unverified; its Crossref abstract is available | Read; status confirmed (abstract) | citations.json, 01_checklist_and_references.md, 05_methods.md, 06_synthesis.md (header, §6, App. B, App. C) | checklist P-25 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the mis-scoped C-001 phrase outside its corrected attribution to the barrier heights, and no other source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Kohonen 1990): checklist item P-24 and the remark in A-05 that a SOM is topology-preserving; A-05's verdict rests on the paper's p. 22. C-007 (Berg & Nyberg 2005, paper ref. [14]): background to D-03 and checklist item P-27; no verdict rests on it. Neither supports a Contradicted verdict or a Critical severity.
