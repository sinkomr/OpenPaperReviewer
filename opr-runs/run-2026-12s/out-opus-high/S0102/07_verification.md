# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning that produced them)
Web access: yes

## 1. Sources

Every outside source cited in phases 1 to 6 was collected by searching the files for citation ids and references: C-001 to C-010, all in the citations table. The paper's own references that were checked by record only in Phase 1 ([1]–[48] other than those read) are not sources the review relies on and are not listed. `verify_citations.py` on `citations.json`: 9 records match, 1 has no identifier (C-009). The "title not found" notes for C-002, C-003, C-005 and C-007 come from MathML and subscript markup in the Crossref titles; compared by hand, the titles agree.

The source texts were reopened (local copies from this run) for every source behind a Critical or Major finding or a Contradicted verdict (C-001, C-002, C-003, C-004, C-005) and for the others with a recorded quotation (C-006, C-007). Each recorded quotation was found verbatim. Also rechecked: the K1 and K2 moments in Table 1 of C-002 (30 K: Ho 1.042, Ru 0.817 µB; 8.1 K: 4.952, 0.524; 1.5 K: 5.856, 0.574), the Gd input "Gd = 7.94, Ru = 1.70, k1 = (0.5, 0, 0)" and the benchmark entry "∼ 1300-1700 G distribution [58]" in C-004, where [58] is arXiv:2610.12726, the paper under review, and "speculated" in C-005.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Doi & Hinatsu, J. Mater. Chem. 12, 1792 (2002) | metadata | could not open | — | keep as unverified; no verdict rests on it (TN of Gd from C-005 and Fig. 3c,d) |
| C-009 | Slichter, Principles of Magnetic Resonance (1990) | none | could not open | — | keep as unverified; Eq. (4) checked against the paper's own data |
| C-010 | Hayano et al., PRB 20, 850 (1979) | metadata | could not open | — | keep as unverified; named only as a reference the paper omits |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

One nuance was added (not an error): C-002 itself calls the 8.1 K Ho moment "nearly saturated (~10.1 µB)". This gives the paper's word "saturation" some basis, although the 1.5 K refinement is larger. Added to E-03 and `ref_18.md`; no verdict changes.

## 2. Numbers

γµ = 2π × 13.554 kHz/G = 0.08516 µs⁻¹ G⁻¹ throughout. Table I: Hloc = 1488.2, 1412.5, 1102.4, 842.1, 781.4 G and τc = 0.0215, 0.0125, 0.0061, 0.0055, 0.0053 µs at 5, 10, 30, 50, 60 K.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, I-1, Topic 4 (Critical C-10) | λ(0) = 691, 362, 108, 57, 47 µs⁻¹ | 690.7, 361.8, 107.5, 56.6, 46.9 | 2γµ²Hloc²τc | yes |
| C-08, C-09, I-1 | H½ = 546–2216 G | 546, 939, 1925, 2135, 2216 G | 1/(γµτc) | yes |
| C-08, I-1 | curves imply Hloc ≈ 40–70 G | 44.2, 67.9, 66.4, 62.6, 59.8 G | √(plateau / 2γµ²τc), plateaus 0.61, 0.835, 0.39, 0.313, 0.275 µs⁻¹ | yes |
| C-08, I-1 | factor 22–34 between tabulated and curve Hloc | 33.6, 20.8, 16.6, 13.4, 13.1 | 1488.2/44.2 … 781.4/59.8 | **no**: 13–34; corrected (correction 1) |
| C-08, I-1 | γµ without 2π: ≈ 280–430 G | 278, 426, 417, 394, 376 G | as above with γ = 0.013554 µs⁻¹ G⁻¹ | yes |
| C-08, C-10, Topic 4 | γµHlocτc = 2.7, 1.5 at 5, 10 K | 2.72, 1.50 | 0.08516 × 1488.2 × 0.0215; × 1412.5 × 0.0125 | yes |
| C-09 | ν = 1/τc reproduces Table I | 46.5, 80.0, 163.9, 181.8, 188.7 MHz | 1/τc | yes (188.7 vs 188.6, rounding) |
| C-04, I-2 | 3000 G = 2 × Hloc, 1.8–3.9 × calculated fields | 2.02; 1.79–3.86 | 3000/1488; 3000/1678.3, 3000/776.8 | yes |
| C-05, I-2 | remaining ZF asymmetry 0.21–0.26 of full; f ≈ 1 | 0.21–0.265; f = 1.5(1 − r) = 1.1–1.2 (≥ 1) | 4.4/21, 5.3/20; (1 − f) + f/3 = r | yes |
| B-06, I-3 | 10.5–22.7 MHz (Ho), 44–69 MHz (Gd) | 10.53–22.75; 44.0, 69.1 MHz | 13.554 kHz/G × 776.8, 1678.3, 3247.9, 5095.2 G | yes |
| E-06 | 277 and 434 µs⁻¹ | 276.6, 433.9 | γµB | yes |
| D-02, I-5 | σ/γµ ≈ 1.2–3.1 G | 1.23–3.05 G | 0.105/0.08516, 0.26/0.08516 | yes |
| B-09, I-7 | ≈ 300–350 G, ×2 → 150–700 G, 13–60 µs⁻¹, 2–9 MHz | 352, 304 G; 12.8–59.6 µs⁻¹; 2.0–9.5 MHz | 1678.3 and 1447.8 G × 1.042/4.952 | yes |
| E-05 (random) | 7.94 µB is g√(J(J+1)); 13 % over 7 µB | 7.937; 13.4 % | 2√(3.5 × 4.5); 7.94/7 | yes |
| E-03 (random) | 1.5 K moments raise fields up to ≈ 18 % | 18.3 % | 5.856/4.952 | yes |
| A-03 (random) | Gaussian at 12 µs ≈ 30 % | 29.6 % | exp(−0.13² × 144/2) | yes |
| B-04 (random) | loss 73–78 % | 72.8–77.4 % | 1 − 5.3/19.5, 1 − 4.4/19.5 | yes |
| D-04 (random) | ≈ 69 % loss for Gd | 67–70 % | 1 − (5.0…5.5)/16.9 | yes |

Values read off figures behind Critical and Major findings were checked again on 300 dpi crops (`/root/opr-work/S0102-opus-high/verify/`): the Fig. 7 plateaus (agree), Fig. 3a and 3c amplitudes (agree), Fig. 3d σ (agrees), Fig. 6a and 6d amplitudes (agree), Fig. 4 ratios. Two readings were wrong: the Ho A1/A2 at 25–46 K is ≈ 0.3–0.8 (0.83 at 43 K), not 0.3–0.5 (E-01; correction 2). The Gd λ at 50 K is ≈ 0.38 µs⁻¹, not 0.55 (D-03, F-01; correction 3). Neither changes a conclusion: the ratio is still far from 2, and the relaxation is still finite.

## 3. Quotations

All 61 claim texts were compared with `paper_flow.txt` by `build_claims.py`: 40 exact, 18 as words only, 3 not found. All 21 that were not exact were then matched with whitespace and hyphenation ignored, and every one is verbatim. The script's differences come from formula spacing ("Ba3 HoRu2 O9", "TN 2") and line-end hyphens. The 8 that belong to Critical or Major findings (B-10, C-05, C-06, D-03, E-01, E-10, F-02, F-05) were also read in the paper by hand. The quotations used in the blocks of Critical and Major findings (p. 5 ratio rule, p. 7 Redfield text and the 2000 G sentence, p. 9 site text, p. 11 Conclusion, Fig. 6 caption, the p. 2 "ZF µSR to investigate Ba3GdRu2O9") were found verbatim.

Locations were checked by searching each PDF page. Three were wrong: the 80 × 80 × 80 grid sentence (A-04) and "electronic dipolar field" are on p. 9, not p. 8, and "electric dipolar fields" is on p. 3, not p. 2 (correction 4). The other locations checked (35 claims) are correct.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`, which reported 0 problems. All 61 rows of the synthesis table (Appendix A) were compared with `claims.json` by script after the corrections: tier, verdict, severity and confidence agree for every claim. Headline claims: 7, none Supported, C-10 Critical, the rest Major with a stated narrower form. Group C's summary counts were updated for C-04.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-10 (Critical) | "Distributed timescales" means that τc varies (21 → 5 ns) and that λ1 ≠ λ2. Hloc depends on the γµ convention. | yes, in C-10 (2) and C-08: λ1 is not fitted, two rates are what two sites give (the paper's own p. 9), and no unit factor works because the ratio varies from 13 to 34 | none: Critical kept. Of strong fields, distributed timescales and confirmed inhomogeneity, no part survives in a narrower form | — |
| C-08 | The plotted curves use another convention or are a separate fit. | yes: with or without 2π the table does not reproduce Fig. 7, and the ratio changes with T | none | — |
| C-04 | The claim concludes only that dynamics survive, and finite LF rates do show dynamics. | partly: the block conceded "true in that generic sense" but kept Unsupported, Major | verdict lowered (Unsupported → Partially Supported), severity lowered (Major → Minor) | Fig. 7a and p. 5 ("Both λ1 and λ2 stay finite over the entire field range"): λ1 ≈ 2 and λ2 ≈ 0.05 µs⁻¹ at 3000 G, 5 K. Relaxation along an applied field needs fluctuating fields, so "dynamic fluctuations survive" stands. Only the premise that 3 kG is sufficient fails, and the inference to regions is C-05 |
| C-05 | Fast-fluctuating regions could be the visible fast A1 component. | yes: the visible total is 0.21–0.26 of full, below the 1/3 tail, so no fully visible dynamic fraction fits | none | — |
| C-13 | Fig. 8c shows finite rates at 2000 G, hence dynamics. | yes: the claim rests on incomplete recovery of the asymmetry, which a static state also gives at a field comparable to the internal field (p. 7) | none | — |
| B-02, B-03 | The paper already lists multiple muon sites (p. 3) and assigns the two components to sites (p. 9). | yes | none: the Conclusion (p. 11) and abstract still use two-component relaxation as evidence of a broad distribution and an inhomogeneous state, so the stated limitation is ignored by the conclusions | — |
| B-06 | The paper states the ISIS frequency limit itself (p. 3). | yes | none: the Conclusion (p. 11) lists missing oscillations as indicating a broad distribution, ignoring the stated alternative | — |
| B-09 | The A1/A2 swap at 43–46 K and the erratic Fig. 8b amplitudes at 52–60 K show the upper scale. | yes: one-point swings without uncertainty, no change in A1 + A2 | none: narrower form (10 K scale) stands, Major | — |
| B-10, F-01 | Gd was fitted with a Gaussian because the data needed it. | yes: no fit of either compound with the other model, no χ²; LF only on Ho (p. 2) | none | — |
| A-03 | The fits reproduce the features, and TN does not depend on Abg. | yes: D-03 and E-02 use the Gaussian amplitude and ratio, which are degenerate with Abg | none | — |
| C-06, C-11 | Hloc of 780–840 G at 50–60 K is large for a paramagnet. | yes: Hloc is inconsistent with Fig. 7, and single-ion Ho3+ fluctuations are not excluded | none | — |
| C-14, C-15 | The paper raises covariance itself (p. 8), and the total asymmetry is conserved. | yes: the p. 5 ratio tests and the Fig. 6 caption still rest on amplitudes | none | — |
| D-02, E-06 | σ peaking at TN is critical broadening of a static distribution. | yes: σ is non-zero at 50 K, 1–3 G wide, and in the tail that static fields do not relax | none | — |
| E-01 | The 2:1 rule is stated only for a purely static state, below TN2. | yes: below TN2 the visible amplitudes are what remains after dephasing, not site fractions; in the paramagnet, where amplitudes would follow sites, the ratio is 1.0–1.7, not 2 | none | — |
| E-02 | "1:2 geometric expectation" means the powder 1/3–2/3 split of a static state. | no | answered with evidence (added to E-02) | — (Fig. 3c: ≈ 69 % lost below TN, so both components lie in the surviving third) |
| E-08, E-09, E-10 | K1 order exists up to ≈ 50 K, so domains are sampled up to 46 K. | yes: K2 only below TN2 (p. 9, C-002, C-003); decoupling also incomplete at 50–60 K | none | — |
| D-03, F-02, F-05 | Each listed signature is observed. | yes: narrower forms stated in each block | none | — |
| F-03, F-04 | Mechanism follows from [20], [22] and anisotropy. | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Factor between tabulated and curve-implied Hloc given as 22–34 | 13–34, varying with T (33.6, 20.8, 16.6, 13.4, 13.1) | group_C.md (C-08), 06_synthesis.md (I-1) | C-08, C-10 | no |
| 2 | Ho A1/A2 at 25–46 K read as ≈ 0.3–0.5 | ≈ 0.3–0.8 (0.83 at 43 K) | group_E.md (E-01), 00_extraction.md | E-01 | no |
| 3 | Gd λ at 50 K read as ≈ 0.55 µs⁻¹ | ≈ 0.38 µs⁻¹ | group_D.md (D-03), group_F.md (F-01), 00_extraction.md | D-03, F-01 | no |
| 4 | Locations: grid sentence and "electronic dipolar field" on p. 8; "electric dipolar fields" on p. 2 | p. 9; p. 3 | 02_claims_registry.md (A-04, E-03), group_A.md (A-04), 06_synthesis.md, 00_extraction.md, ref_35.md | A-04 | no |
| 5 | C-04 judged Unsupported, Major, although its conclusion (dynamics survive) holds | Partially Supported, Minor; defence note added; I-2 heading and text, Minor list, "What the paper establishes", Appendix A, Topic 1 of 05_methods, group C summary updated | group_C.md, 06_synthesis.md, 05_methods.md, claims.json | C-04 | yes |
| 6 | E-02 did not answer the powder-split reading of "1:2" | answer added (Fig. 3c lost fraction) | group_E.md | E-02 | no |
| 7 | C-002 calls the 8.1 K Ho moment "nearly saturated"; not recorded | nuance added | group_E.md (E-03), ref_18.md | E-03 | no |
| 8 | C-002 title in Appendix B shortened ("magnetic ordering ... in Ba3HoRu2O9") | full title | 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so no use of an erroneous source remains. A search of every phase file for "22–34", "0.55 µs⁻¹" and "0.3–0.5 at 25–46 K" finds no remaining instance.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 (Doi & Hinatsu 2002, [21]): the paper's synthesis reference (A-01) and its citation for TN ≈ 14.5 K (D-04, D-07). No verdict rests on it; TN is taken from C-005 and the paper's Fig. 3c,d.
- C-009 (Slichter, [36]): the source of Eq. (4). The Redfield check (C-08, C-10) uses the equation as the paper prints it, not the book.
- C-010 (Hayano et al. 1979): named in the references section as a reference the paper omits. Nothing rests on it.
