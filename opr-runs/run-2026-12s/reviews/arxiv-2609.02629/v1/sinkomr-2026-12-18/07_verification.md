# Verification log

Done in a fresh context: yes (a separate agent that had the skill's rules, rubric, phase files and templates, the paper and the review folder, but not the reasoning behind Phases 0-6)
Web access: yes (arxiv.org, export.arxiv.org, api.crossref.org, api.semanticscholar.org; the network proxy refused publisher hosts, which were not probed further)

## 1. Sources

Collection: the citations table was rebuilt from every `C-nnn` id in phases 1-6, the Phase 1 checklist benchmarks (P-23 to P-37) and the paper's references that the review discusses. It now holds 24 entries (C-001 to C-024). C-001 to C-016 keep the ids used in the Phase 3-5 files and the synthesis. C-017 to C-022 are the six checklist benchmarks (they had ids only in the synthesis Appendix B). C-023 (ref. 4, the record with two corrections) and C-024 (ref. 36, named in H-08) were added because the synthesis and a scrutiny block mention them. Record lookup (`verify_citations.py`): 23 of 24 records match the reference text (first author, year, title); C-017 (JCGM 100:2008) has no DOI. The preprint-read sources (C-003, C-005, C-008, C-014, C-015) are listed under the published DOI, and the preprint was the text read. The only record notice is on ref. 4 (C-023: two corrections, background citation only).

Every source marked confirmed was re-opened in this run (full text from `/root/opr-work/S0033/src/` or the abstract fetched again from Crossref or Semantic Scholar), and its recorded quotation was found in the text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Ortuño et al. 2022 (paper's ref. 42) | abstract | could not open (13.8 not seen) | — | F-06 stays on the paper's own inputs; stays unverified |
| C-004 | Zhang et al. 2024 (ref. 32) | metadata | could not open | — | A-04 judged on ref. 33 and the paper's data |
| C-006 | Liu et al. 2016 (ref. 34) | abstract (one sentence) | could not open | — | A-05 is the paper's own PL observation; no change |
| C-007 | Maczka et al. 2008 (ref. 38) | abstract | could not open (abstract has no assignment) | — | D-02 judged on ref. 39; access level corrected from metadata to abstract in `04_references/ref_38.md` |
| C-009 | Corby et al. 2018 (ref. 41) | abstract | could not open (abstract silent on XPS) | — | F-10 judged on the paper's own data |
| C-010 | Liu et al. 2020 (ref. 43) | abstract | could not open | — | G-03 judged on the paper's own PL energies |
| C-017 to C-022 | Checklist benchmarks (JCGM; Lazić; Egerton; Denev; Rosenbaum; Freysoldt) | none, metadata or abstract | could not open | — | no finding rests on them |
| C-023, C-024 | Ref. 4 (Evans et al.), ref. 36 (Zhang et al.) | metadata | could not open | — | background only |

Valid (opened, and the recorded quotation supports the statement the review attaches to it): C-002, C-003, C-005, C-008, C-011, C-012, C-013, C-014, C-015, C-016 (10 sources). C-002 and C-016 were read at abstract level only, and the review attaches nothing to them beyond what the abstract says. C-003, C-005 and C-008 support in part, exactly as Phase 4 states (nickelates, not Bi₂WO₆; three and seven orders, not a ranking; mode assignment B₁+A₂, wording "equatorial" not in the source).

No source was found to be misattributed, unsupported, nonexistent or otherwise wrongly described. Two small misdescriptions of what a source says were corrected (section 6). The three sources behind Major findings (C-011 for the substrate control, C-012 for hydrogen, C-014 for k_F l) were all opened in full text: C-011 and C-012 say what the review needs and no more (Ar-ion etching of SrTiO₃, and hydrogen insertion in WO₃ by an acid-contact route, in both cases another system, which the review states).

## 2. Numbers

All inputs are the paper's unless marked. Constants: e = 1.602177×10⁻¹⁹ C, ħ = 1.054572×10⁻³⁴ J s, k_B = 8.6173×10⁻⁵ eV/K.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, synthesis: current ratio | ≥ 1.4×10⁹ | 1.4×10⁹ | 1.4 mA / 1 pA (pristine "below 1 pA at 5 V", p. 4; the paper's own wording gives a lower bound) | yes |
| F-01: Hall density | 1.24×10¹⁹ cm⁻³ | 1.236×10¹⁹ cm⁻³ | n = 1/(e·1.01 Ω/T·500 nm) = 1/(1.602×10⁻¹⁹ × 1.01 × 5×10⁻⁷) = 1.236×10²⁵ m⁻³ | yes |
| F-01: Hall mobility | 5.1 (paper: 4.24) cm²/V·s | 5.10 cm²/V·s | μ = 1/(e n ρ) = 1/(1.602×10⁻¹⁹ × 1.236×10²⁵ × 9.90×10⁻⁴ Ω m) = 5.10×10⁻⁴ m²/V·s; ρ needed for 4.24 is 1.19×10⁻³ Ω m | yes |
| F-03: resistivity ratio | 4.96 for both R and ρ | 4.960 (ρ), 4.958 (R); w·t/L = 9.90×10⁻⁴/7918 = 1.25×10⁻⁷ m, so w/L = 0.25 for t = 500 nm; ρ(1.8 K) = 39261 × 1.25×10⁻⁷ = 4.91×10⁻³ | as shown | yes |
| F-04: power-law exponent from the endpoints | 0.313 | 0.313 | ln(39261/7918)/ln(300/1.8) = 1.601/5.116 | yes |
| F-02, F-07: k_F | 0.72 Å⁻¹ | 0.072 Å⁻¹ | k_F = (3π² n)^(1/3) = (3π² × 1.236×10⁻⁵ Å⁻³)^(1/3) = (3.66×10⁻⁴)^(1/3) = 0.0715 Å⁻¹ | **no: decimal slip in the text; corrected to 0.072** |
| F-02: mean free path and k_F l | l ≈ 0.2 nm; k_F l ≈ 0.14 | l = 0.200 nm; k_F l = 0.143 (0.17 with μ = 5.1) | l = ħ k_F μ/e = 1.0546×10⁻³⁴ × 7.15×10⁸ × 4.24×10⁻⁴ / 1.602×10⁻¹⁹ = 2.0×10⁻¹⁰ m; k_F l = 0.0715 Å⁻¹ × 2.0 Å. The printed k_F slip did not enter l or k_F l | yes |
| F-02, F-07: W and "nominal" density | 8.2×10²¹ cm⁻³; Hall = 0.15 % of it (0.12 % of 10²²) | 8.2×10²¹; 0.151 % (0.124 %) | cell volume 5.44 × 5.46 × 16.4 Å = 487 Å³, 4 W per cell → 8.21×10²¹ cm⁻³; 1.24×10¹⁹/8.21×10²¹ | yes |
| F-07: W⁵⁺ fraction and electron density | 5-10 % (read ± 3 %) → 4-8×10²⁰ cm⁻³ | 13 % by pixel area of Fig. 4g (native image, dark-pink area above the baseline strip over the rest of the pink area) → 1.1×10²¹ | 0.05-0.15 × 8.2×10²¹ = 4-12×10²⁰ | partly: the upper end was higher; text widened to 5-15 % and 4-12×10²⁰. The finding stands (value still between the Hall density and 10²² cm⁻³) |
| F-06: N₂D | 1.45 eV⁻¹Å⁻² (paper 1.4) | 1.441 | 10.7 / (5.44 × 5.46 / 4 = 7.43 Å²) | yes |
| F-06: ξ from the paper's inputs | 164 Å = 16.4-16.5 nm | 164.6 Å (167 Å with the paper's rounded N₂D = 1.4) | ξ = [13.8/(k_B T₀ N₂D)]^½ = [13.8/(8.617×10⁻⁵ × 4.1 × 1.441)]^½ = 164.6 Å | yes |
| F-06: ξ in lattice units | ≈ 30 | 30.3 | 164.6 Å / 5.45 Å | yes |
| F-06: ξ if 10.7 states/eV belong to the whole cell | 46 nm (range 16-46) | 46.6 nm | N₂D = 10.7/(2 × 29.7 Å²) = 0.180; ξ = [13.8/(3.533×10⁻⁴ × 0.180)]^½ = 466 Å | yes (an alternative reading, as the review labels it) |
| F-05: T₀/T range | 0.2-2.3 | 0.21-2.36 | T₀ = 4.26 K (my fit); T from 20.5 K to 1.81 K | yes |
| F-05: refit of the digitised Fig. 4c points | rms 0.017 (T^-1/3), 0.011 (T^-1/4), 0.029 (T^-1/2), 0.008 (ln T), slope −0.29, T₀ 4.3 K | 0.0173, 0.0113, 0.0292, 0.0072, slope −0.294, T₀ = 1.6207³ = 4.26 K | independent re-digitisation (below) | yes |
| F-13: W 4f₇/₂ (W⁶⁺) | 34.84 → 35.42 eV | 34.84 → 35.43 eV (shift 0.59) | peak maxima of the filled components in the native 200 ppi image (panels e, g), against the major ticks 40-32 eV at 61 px/eV | yes |
| F-13: Bi 4f₇/₂ (Bi³⁺) | ≈ 158.5 → 159.1-159.2 eV | 158.52 → 159.12 eV (shift 0.60); Bi 4f₅/₂ 163.82 → 164.45 | peak maxima in panels d, f against the major ticks (panel d 40.6 px/eV, panel f 37.5 px/eV, ticks taken as 168-156 eV) | yes |
| F-11: new Bi doublet | 156.7 and 162.0 eV, splitting 5.3 | 156.75 and 162.05 eV; 5.30 | peak maxima of the dark-blue components in panel f | yes |
| F-09: W⁵⁺ position | 4f₇/₂ ≈ 34.3 eV | 34.30 eV (4f₅/₂ about 36.7) | dark-pink component maxima in panel g | yes |
| F-12: Bi⁰ area relative to Bi³⁺ | 0.3-0.5 (± 0.15) | 0.49 (visible pixel areas 9702 / 19856; the Bi³⁺ area partly hidden behind the Bi⁰ doublet, so this is an upper estimate) | pixel counts of the two fill colours in panel f | yes (upper end of the stated range) |

Re-digitisation of Fig. 4c (done from the image embedded in the PDF, a 1149 × 1259 px raster at 200 ppi, so a 300+ dpi crop adds no resolution): marker centres were found by a 9 × 9 px template match on the blue squares and checked against a 3× enlargement (17 markers, matching the 17 in the review). Axes were calibrated on the major ticks (x: T^-1/3 = 0.4-0.8 at 55.1 px per 0.1; y: ln R = 9.8-10.4 at 419 px per unit; calibration residual 0.0005). The points run from T = 20.5 K to 1.81 K, ln R from 9.851 to 10.579. Fits (ln R against the variable named; two parameters each):

| Variable | slope | rms residual | largest residual |
|---|---|---|---|
| T^-1/3 (2D Mott) | 1.621 | 0.0173 | 0.038 |
| T^-1/4 (3D Mott) | 1.868 | 0.0113 | 0.025 |
| T^-1/2 (Efros-Shklovskii) | 1.427 | 0.0292 | 0.063 |
| ln T (power law) | −0.294 | 0.0072 | 0.019 |

Residuals about the T^-1/3 line run from −0.027 at the high-T end through +0.022 in the middle to −0.038 at the lowest-T point, a systematic curve. With only the points at or below 20 K the result is the same (T^-1/3: rms 0.0164; ln T: slope −0.2945, rms 0.0073). The review's statements (rms 0.017 and 0.008, slope −0.29, T₀/T ≤ 2.3) reproduce; its stated reading uncertainty (± 0.008 in ln R) is larger than my estimate of about ± 0.003, which makes the review's statement more conservative, not less. F-05 therefore stands.

The Bi 4f/W 4f figures rest on the axes' tick labels as printed; in panel f the tick spacing (37.5 px per 4 eV) differs from panel d (40.6 px), so that the Bi³⁺ position in the treated film (159.12 eV) carries a reading uncertainty of about ± 0.1 eV; the shift of 0.60 eV against the stated "approximately 0.6 eV" is the same in the W and the Bi data.

## 3. Quotations

- Claim texts: `build_claims.py --paper` matched 55 of 63 exactly, 4 as words only and 4 not at all. I compared all eight by hand against the paper text with hyphenation, page numbers and sub/superscripts normalised: B-02, C-01, C-06, C-09, C-08, E-04, F-01 and G-02 are verbatim. The differences are only the loss of a hyphen at a line end ("lowconductance", "long-rangeordered", "highconductivity", "insulator-toconductor") or a page number inside the text, and Unicode subscripts. C-06 and C-09 are headline claims behind Major findings; both are verbatim from the abstract.
- Quotations from the paper inside the scrutiny blocks, `05_methods.md` and the synthesis (every quoted string of 25 or more characters) were matched mechanically. Four were not verbatim and were corrected: C-04 ("confirming stoichiometric quality" → "confirming the stoichiometric quality"); C-07 ("Uniformly ... across the entire film" → the paper's "uniformly from the interface to the surface across the entire single-crystalline film"); the synthesis and F-12 wording "phase-pure, isostructural" (two separate words of the paper, now quoted separately); and a paraphrase in F-07 that had been put in quotation marks ("pairs become singles", now unquoted). The other unmatched strings were artefacts of quotation pairing (text between two quoted phrases) or deliberate ellipses.
- Quotations from outside sources: every quotation in `citations.json` was found in the opened text. The Hong et al. sentence starts at "of SNO films" because the source's rho symbol is lost in extraction. The Gruverman et al. phrase "insufficient to confirm the ferroelectric behavior" is from a caption about hysteresis loops alone; Phase 4 had written it as about "PFM measurements alone" and as from Fig. 3 (corrected to hysteresis loops, Fig. 1 caption).
- Table 8 of Djani et al. (an image in the preprint) was viewed: the line measured at 703 cm⁻¹ (calculated 686) is B₁(TO) + A₂, νₐ(O'₁, O''₁), as Phase 4 states.
- Not matched and not belonging to a Major finding: none remain.

## 4. Consistency

`build_claims.py` (run before and after the corrections): 63 claims, no claim without a block, no value outside the rubric, no headline claim with a severity that breaks the headline rule, no difference between the blocks and the registry. Verdicts: 17 Supported, 32 Partially Supported, 14 Unsupported, 0 Contradicted, 0 Cannot Evaluate; severities: 12 Major, 33 Minor, 1 Cosmetic, 17 none. I compared the synthesis Appendix A and the headline table with the blocks: no claim differs in verdict, severity or confidence between its scrutiny block, the synthesis table and `claims.json` (the validator checks the same). `claims.json` was rebuilt with `--write` after the block edits listed in section 6.

## 5. Defence pass

For each Major finding I wrote the strongest reply from the paper itself, then rated the severity again on the rubric's tests only (Critical: a headline claim does not stand in any form the evidence supports; Major: a headline claim or substantial conclusion must be narrowed, but survives; Minor: every conclusion stands as written after a caveat). No finding is Critical because every headline claim keeps a narrower supported form. All twelve stay Major: each, if right, narrows a headline claim or a conclusion that the abstract, the Conclusion or a section's closing summary states, and none is a caveat that the paper already makes.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (structural reversal) | The abstract's "removes the vacancy superstructure and restores the initial state" is shown by the return of transparency and the pA current after O₂ plasma (Fig. 1b, 1g), and the structure and the conductivity are linked by the paper's whole argument; a second N₂ plasma re-blackens it. | yes, B-03 block: the only post-O₂ data are current and colour; "removes the superstructure" is an inference; the review keeps B-01/B-02 as established | none | — (Fig. 1g and Fig. 1b show no structural probe after an oxygen-plasma step; the methods list no such measurement) |
| C-06 (long-range-ordered vacancy superstructure) | Three zone axes of iDPC show the same ordered oxygen-column change (Fig. 2d-f, S2, S3), the DFT model built from it reproduces the images and gives the insulator-metal change (Fig. 3), W⁵⁺ appears (Fig. 4g), Raman/SHG/PFM show higher symmetry, and the sharp boundary in S3 shows a collective transition. | yes, C-06 block (i)-(iii), alternatives 1-5 | none | — (images are one probe, no oxygen content or superlattice reflection is given; Fig. 1e shows no extra reflections) |
| C-09 (selectivity for the [WO₄]²⁻ layers) | The images show the change next to W columns and the DFT model removes oxygen only there; the electrons at E_F sit in the W-O layers (Fig. 3f). | yes, C-09 block: the model removes oxygen only from the W-O layers by construction, and the text itself reports changes at the Bi-O/W-O interface (p. 6) and the Bi 4f spectrum changes | none | — (p. 6 "paired oxygen columns at the interface between the bismuth-oxygen and tungsten-oxygen layers are reduced to single columns") |
| C-10 (order as the direct cause) | The only change visible in the lattice is the oxygen ordering; the DFT model with that ordering turns metallic; the reversibility under O₂ plasma links oxygen to conduction. | yes, C-10 block: coexistence of two changes in one film; no variation of one at fixed other; paper's own DFT-vs-hopping discrepancy | none | — (no plasma-dose series or disordered-reduction control appears in the paper) |
| D-06 ("symmetry purification" aligns with ordering) | The model relaxes to a structure "with enhanced symmetry" (p. 9), and the symmetry loss is seen in three probes (XY Raman, SHG, PFM). | partly: E-01 covers the model; D-06 did not mention the paper's own sentence | answered with evidence: the sentence was added to D-06 (the model's symmetry is given only in words, with no space group or selection rules; Raman XX of the treated film keeps all pristine modes, Fig. 2g, S4) | p. 9 "converges to a state with enhanced symmetry" (a statement, not an analysis); verdict and severity unchanged |
| F-05 (well-defined 2D Mott VRH below 20 K) | Fig. 4c is visibly linear, Arrhenius fails (S7), the 2D picture fits the layers, and T^-0.3 at higher T is stated separately. | yes, F-05 block (T₀/T ≤ 2.3; curvature; refit) | none; refit independently reproduced (section 2) | — (the paper itself reads the whole range as "a common underlying physics", p. 12, which is the power-law reading; Fig. 4c covers a factor 2.1 in R) |
| F-07 (99.9 % localised) | The nominal 10²² cm⁻³ follows from the vacancy structure the images show (one of each oxygen pair removed) and is labelled "nominal"; a Hall density far below it is a standard sign of localisation. | yes, F-07 block (model density not measured; XPS and image reading imply other values; k_F l) | none; numbers recomputed (section 2); W⁵⁺ range widened to 5-15 % without changing the conclusion | — (Methods and p. 12 give no measured vacancy density; the 10²² cm⁻³ equals the DFT model's 1 e per formula unit, 8.2×10²¹) |
| F-12 (electrons redistributed to [Bi₂O₂]²⁺, driven by an internal field) | Fig. 4f shows Bi reduced, which is what "electrons redistributed toward Bi" means; the text says "reduction of Bi species", not metallic Bi. | yes: the review grants the observation (F-11 Supported) and judges only the offered interpretation | none | — (Fig. 4f labels the doublet "Bi⁰" and the paper tests neither the internal-field mechanism nor a second phase) |
| G-05 (phenomenon also in Bi₂MoO₆) | Fig. 5 shows the same black, conducting state, PL loss and SHG loss after the same treatment, and p. 15 says the H₂/NH₃ plasma results hold. | yes, G-05 block (no structure, reversal or cycling for BMO) | none | — (Fig. 5 and S8 contain a photograph, one I-V pair, PL, SHG and pristine PFM only) |
| G-06 (generality across the family) | The abstract says only "suggesting its generality", and BMO is a second family member with a different B-site element. | yes, G-06 block (the abstract's hedge is noted; p. 3 and p. 15 say "confirming" and "demonstrate") | none | — (p. 3 "confirming that this is a general feature of the Aurivillius family"; two n = 1 d⁰ members) |
| G-08 (reductive plasma, not dopant incorporation) | H₂, NH₃ and N₂ plasmas give the same colour, so the specific species (N) does not matter; "reductive" includes H as a reductant. | yes, G-08 block (hydrogen is itself an incorporated species and is in two of three plasmas; no H/N/O measurement) | none | — (Fig. S9 is photographs only; C-012 shows hydrogen alone can colour and metallise WO₃) |
| H-06 (new paradigm for atomic-scale defect engineering) | The paradigm is the plasma route to a reversible conductance switch with a structural basis shown by iDPC. | yes, H-06 block (the electrical switching is established; the ordered defect lattice is not) | none | — (abstract; Fig. 1 and 2; the headline-severity rule: a narrower form stands, so Major) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | k_F printed as 0.72 Å⁻¹; the correct value for n = 1.24×10¹⁹ cm⁻³ is 0.072 Å⁻¹ (l and k_F l in the same sentence were already right) | value corrected | `03_scrutiny/group_F.md` | F-02 | no |
| 2 | W⁵⁺ area read as 5-10 % of W⁶⁺; a pixel-area estimate of Fig. 4g gives about 13 % | range widened to 5-15 %, electron density to 4-12×10²⁰ cm⁻³ | `03_scrutiny/group_F.md` | F-07, F-09, F-10 | no |
| 3 | Four quotations from the paper not verbatim (C-04, C-07, F-07 paraphrase in quotation marks, "phase-pure, isostructural") | made verbatim or unquoted | `03_scrutiny/group_C.md`, `03_scrutiny/group_F.md`, `06_synthesis.md` | C-04, C-07, F-07, F-12 | no |
| 4 | Gruverman et al. quotation attributed to "PFM measurements alone" and to Fig. 3; it concerns hysteresis loops alone, in the Fig. 1 caption | corrected | `04_references/ref_X3.md`, `citations.json` | D-05 | no |
| 5 | Ref. 38 recorded at metadata level; the record has a one-sentence abstract that does not decide the point | access changed to abstract; still could not open | `04_references/ref_38.md`, `06_synthesis.md` (Appendix B) | D-02 | no |
| 6 | Citation ids of the six checklist benchmarks and two background references existed only in the synthesis (C-017 to C-022) or nowhere | full entries C-017 to C-024 written; ids C-018 and C-021 added where blocks name their benchmarks | `citations.json`, `06_synthesis.md`, `03_scrutiny/group_C.md`, `03_scrutiny/group_F.md` | C-04, C-05, F-05 | no |
| 7 | D-06 did not mention the paper's own statement that the relaxed model has "enhanced symmetry" | sentence added (answers the authors' strongest reply) | `03_scrutiny/group_D.md` | D-06 | no |

No severity or verdict changed, so no severity needed to be changed in the synthesis or in `claims.json`; `claims.json` was rebuilt from the blocks with `build_claims.py --write`.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as one), no "0.72 Å⁻¹", and no use of an unverified source as the basis of a Contradicted verdict or a Critical severity (there are none of either; the Major findings that cite outside sources rest on C-011, C-012, C-014, which were opened in full text).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-001 (ref. 42, the constant 13.8): used in F-06 (ξ ≈ 16.5 nm); the arithmetic reproduces from the paper's own inputs, and the constant was not seen in the source.
- C-004 (ref. 32, V₂O₃): used in A-04 ("among the most extreme"), judged on ref. 33 and the paper's data.
- C-006 (ref. 34, 2.75 eV gap), C-009 (ref. 41, W⁵⁺ as vacancy evidence), C-010 (ref. 43, narrower gap of Bi₂MoO₆), C-007 (ref. 38, mode assignment): each is a reference the paper cites for a supporting statement (A-05, F-10, G-03, D-02); the review's verdicts rest on the paper's own data for these.
- C-017 to C-024: checklist benchmarks and two background references; no finding rests on them.

Other verification facts: all twelve Major findings were re-derived from the paper itself (numbers, figure images or text), and none depends on an unverified source.
