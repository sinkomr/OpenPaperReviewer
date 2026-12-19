# Verification log

Done in a fresh context: yes. Phase 7 was done by a separate agent (Claude Sonnet 5.5, `claude-sonnet-5-5`, as its system prompt names it) that had the phase files, the review folder and the paper text but not the reasoning that produced Phases 0–6. It did not write any of the earlier blocks. Every edit listed in section 6 was made by this Phase 7 agent; `run.json` and `prompt.md` were not touched (the person coordinating the run completes them).
Web access: yes (Crossref, OpenAlex, arXiv reachable; APS, OSTI and the Uppsala DiVA archive are blocked by the network proxy and were not retried).

Tools run, in the order the skill gives: `verify_citations.py` on `citations.json` (20 matches, 3 without identifier, before the corrections; 25 matches, 4 without identifier after them); `build_claims.py ... --paper paper_raw.txt` (0 problems, 17 warnings before; 0 problems, 16 after, and `--write` for `claims.json`); `validate_review.py` at the end. The same record lookup was re-run on the paper's own reference list (49 entries with a DOI): 49 matches, 4 flagged only because a title carries a formula (Refs. 20, 21, 28, 34, as Phase 1 said).

## 1. Sources

Every source of `citations.json` was looked up again in this phase: the OpenAlex works API with a `doi:` identifier (abstract) and Crossref (record) for the 23 with a DOI; the recorded quotation was searched in the abstract text (LaTeX removed) and read against the statement the review attaches to it. No source was read in full text: the full texts are behind publisher walls or blocked hosts. Where the abstract does not contain the statement the review attaches, the source is `unverified` even though its abstract was opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | WHH, Phys. Rev. 147, 295 [28] | abstract | error | unsupported | B-01 said the abstract gives "the dirty-limit form with spin effects"; it says only that Hc2 theory is extended to Pauli paramagnetism and spin-orbit scattering. Statement corrected in B-01; status `corrected`. The dirty-limit curve was recomputed here (section 2) |
| C-016 | Beasley, Mooij, Orlando, PRL 42, 1165 [45] | abstract | error | unsupported | E-02 attributed to the abstract that T_BKT lies close to the mean-field Tc at low R□; the abstract gives only the T_KT–R□ relation. Statement corrected in E-02 (now the reviewer's own estimate); status `corrected` |
| C-005 | de Gennes, Rev. Mod. Phys. 36, 225 [15] | abstract | could not open beyond abstract | — | abstract has no Cooper-limit formula; formula checked by derivation (ref_15.md); stays unverified |
| C-012 | Orlando et al., PRB 19, 4545 [34] | abstract | could not open beyond abstract | — | abstract has no dirty-limit relation; B-03 checked by recomputation; stays unverified |
| C-017 | Finkel'stein, Physica B 197, 636 [18] | metadata | could not open | — | no abstract anywhere; the formula is the one printed in S8 of the paper (F-01 had called it "recalled") |
| C-018 | Backlund thesis [1] | none | could not open | — | search repeated once (OpenAlex title search: no record; DiVA blocked). A-05 and F-07 stay Cannot Evaluate |
| C-019 | Fogel', Kolin'ko, Glazman 1985 [49] | metadata | could not open | — | found once in OpenAlex (W124217801: title, three authors, 1985, JETP; landing page on osti.gov, blocked; no abstract). Record exists; source not opened. G-05 stays Cannot Evaluate |
| C-020 | Kittel [6] | none | could not open | — | textbook. Its inputs were cross-checked (section 2, F-02) |
| C-021 | Anderson, Kim, Rev. Mod. Phys. 36, 39 [37] | abstract | could not open beyond abstract | — | abstract is a general review of flux creep; it does not state the regime of validity P-25 attaches to it |
| C-023 | Ravensburg et al., Thin Solid Films 761, 139494 [30] | abstract | could not open beyond abstract | — | abstract is about Fe layers; it says nothing on contact geometry (P-29) |
| C-024 | Bardeen, Stephen [23] | abstract | could not open beyond abstract | — | new entry (C-03 states the linear law R = Rn H/Hc2 and attributes it to [23]); abstract does not state it |
| C-025 | Ambegaokar, Baratoff [8] | abstract | could not open beyond abstract | — | new entry (G-07 states that Ic Rn scales with the gap); abstract does not state it |
| C-026 | Tinkham [7] | none | could not open | — | new entry; textbook behind the dirty-limit λ and the factor 2.65 used in D-04, D-05, E-02 |
| C-027 | Blatter et al., Rev. Mod. Phys. 66, 1125 [40] | abstract | could not open beyond abstract | — | new entry; the 1/16π prefactor (D-05) is not in the abstract |
| C-028 | Fisher, PRB 22, 1190 [42] | abstract | could not open beyond abstract | — | new entry; same |
| C-029 | Feigel'man, Geshkenbein, Larkin, Physica C 167, 177 [41] | metadata | could not open | — | new entry; no abstract in Crossref or OpenAlex |

Valid: C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-013, C-014, C-015, C-022 (13 sources). Corrections to their records: C-003's quotation had an ellipsis that dropped the system (oxide interfaces, a random-resistor model; the source supports the statement in a different system), now quoted in full; C-008's quotation was cut off after "(5.379" and is now the complete sentence (the abstract also gives an intrinsic Tc of 5.414 ± 0.010 K); C-011 supports the trend only in part (critical thickness in S/F multilayers); C-022 was `unverified` and is now `confirmed` at abstract level (it supports that in-plane and out-of-plane parameters are obtained by reciprocal-space mapping). New entries C-024 to C-029 were added because the review's own text states something attributed to those works or leans on them (rule 4). 13 confirmed, 2 corrected, 14 unverified: citation verification is `partial`.

Statements that stay marked as resting on unverified sources: B-03 (C-012), F-01 (C-017), F-02 inputs (C-020), the Cooper-limit form of Eq. (7) in F-02, F-03, F-04 (C-005), D-05 (C-026 to C-029), C-03 (C-024), G-07 (C-025), A-05, F-07 and A-03's context (C-018), G-05 and E-04 (C-019). No Critical or Major finding and no Contradicted verdict exists, so none of them is forced to change.

## 2. Numbers

All figures below were recomputed by the Phase 7 agent in `python3 -I` with the standard library and numpy (scratch script `recompute.py`), constants CODATA. The Phase 3–5 values are those of the scrutiny blocks and `05_methods.md`. No value read off a figure is used by a Critical or Major finding (there is none), so no figure was re-read; those values are listed as read.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 41% and 61% below 5.4 K | 40.9% and 60.6% | (5.4 − 3.189)/5.4 and (5.4 − 2.125)/5.4 | yes |
| A-03 | c − 3.078 = 0.002, 0.021, 0.124 Å; Δc/aV 2.38% | 0.002, 0.021, 0.124 (also 0.011, 0.059); 3.63, 2.05, 5.78, 2.38, 1.75% for the five films | Table I c against 3.078; (c − 3.027)/3.027 | yes |
| A-04 | c = 3.0780 Å; 3.0774 Å with 4.2 K constants | 3.0776 (231.0, 120.2 GPa, a_s unrounded; 3.0780 with a_s = 2.978); 3.0771 (3.0774 with a_s = 2.978) | 3.027 + (2·120.2/231.0)(3.027 − 4.212/√2) | yes, to rounding |
| A-04 | volumes −1.55% (122 Å) and −0.88% (90 Å) | −1.49% (c = 3.080) or −1.56% (c = 3.078); −0.89% (c = 3.099) | a_s²c/aV³ − 1 | no: figures corrected; paper's 1.5% and 0.9% agree |
| S8 (paper) | tetragonal ratio 1.034 and 1.041 | 1.034 and 1.041 | c√2/aMgO | yes |
| B-01 | S·Tc = 0.657 and 0.665 T; ξ(0) = 22.4, 22.2 nm | 0.657, 0.665 T; 22.38, 22.24 nm | 0.206 × 3.189; 0.313 × 2.125; √(Φ0/(2π S Tc)) | yes |
| B-01 | S·Tc over the 10–90% criteria 0.64–0.77 and 0.55–0.74 T | 0.638–0.765 and 0.552–0.744 | 0.20–0.24 × 3.189; 0.26–0.35 × 2.125 | yes |
| B-01 (S3) | Pauli limit 5.9 and 3.9 T | 5.87 and 3.91 T | 1.84 × Tc | yes |
| B-02 (S3, not recomputed in Phase 3) | WHH 7.5% below the line at t = 0.6; Hc2(0) = 0.693 S Tc | 7.5% (ratio 0.925) and 0.693 | ln(1/t) = ψ(½ + h̄/2t) − ψ(½), h̄ = 4H/(π² S Tc), solved by bisection | yes |
| B-03 | D = 5.33 and 3.51 cm²/s | 5.326 and 3.505 | 4kB/(π e S) | yes |
| B-04 | ρ = 3.78 and 8.98 µΩ cm | 3.78 and 8.98 | R□ d_V | yes |
| B-04, Topic 4 | F = 4.194, 3.0925 (infinite sheet); 2.35–2.41, 2.196 (image) | 4.194, 3.093; 2.350–2.405 (edge distance 0.48–0.54 mm), 2.196 | F = 2π/(L0 + L1) with the S1 spacings and image contacts | yes |
| S1 / D-03 | sheet current K = 0.23–0.29 A/m, mean 0.24 (90 Å, 1 mA) | 0.228–0.291, mean 0.241 | superposition of source, sink and their images between contacts 2 and 3 | yes |
| C-01, Topic 2 | 10 mT = 49 mK in T*; 5 mT = 16 mK | 48.5 and 16.0 mK | ΔH/S | yes |
| C-02 | 5–19 mK at 0.27 T | 4.9 ± 5.4 and 18.9 ± 2.4 mK | slopes 18 ± 20 and 70 ± 9 mK/T × 0.27 T | yes |
| C-03 | 218 mK; ratios 1.8 and 2 | 218 mK; 1.80 and 1.98 | (0.31 − 0.265)/0.206; 0.9/0.5, 0.99/0.5 | yes (the reference of "Hc2" is ambiguous, see section 6 item 10) |
| C-05 | 80 mK more would give about 165 mK | 163 mK | 83 + 80 | yes |
| C-06 | 7σ; widening about 19 mK | 7.5σ; width factor 1.29 (24 mK on 83 mK) for g = 0.045, 19 mK from the slope | 0.045/0.006; 1 + g μ0H/S² | yes |
| D-01 | departures 0.012, 0.034, 0.066 in ln R (windows 0.06, 0.10, 0.14 K, U/kB = 200 K, T = 2 K) | least-squares line 0.015, 0.042, 0.084; minimax line 0.011, 0.031, 0.061 | −U/T against the straight line in T over each window | no: Phase 3 figures slightly low; conclusion unchanged (1–9% in R against ln R spans of 3, 5, 7) |
| D-02 | −41% and −9% (236 → 140 K; 236 → 214 K); 35% below at H_ref = 10 mT | −40.7%, −9.3%, 34.6% | 1 − 140/236; 1 − 214/236; 1 − 140/214 | yes (values read off Fig. 4b, ±5 K) |
| D-02 | measured 48%, 28%, 17% below shift-only (H_ref = 5, 15, 20 mT) | S5 gives 50%, 35%, 25%, 17% for 5, 10, 15, 20 mT | text of S5 | no: block corrected to the paper's figures |
| D-02 | S lower by 7% moves the shift-only decrease by about 0.6% | T² factor 0.891 → 0.899: about 0.8 points (under 1) | ((T − 0.112)/T)² and ((T − 0.104)/T)² at T = 1.95–2.05 K | no: 0.6 corrected to 0.8; "under 1%" holds |
| D-03 | hop energy 16 K at 10 mT; 23 K and 8 K at 5 and 45 mT | 16.3, 23.1, 7.7 K | K Φ0 a0/kB with K = 0.24 A/m, a0 = (Φ0/B)^½ | yes |
| D-03 | barrier U0(1 − t) ≈ 7–17 K at 10 mT | 16.1 K (T = 1.98 K) to 7.2 K (T = 2.06 K) | 236 K × (1 − T/2.125) | no: 7–16 K; unchanged conclusion |
| D-04 | a0 = 0.64–0.20 µm; λ = 216, 114 nm; Λ = 10.3, 2.1 µm | 0.643–0.203 µm; 215, 114 nm; 10.30, 2.13 µm | (Φ0/B)^½; λ² = ħρ/(π μ0 1.764 kB Tc); Λ = 2λ²/d | yes |
| D-05 | ε0d/kB = 3.80×10³ K; ×2.65 = 1.0×10⁴; /16π = 200 K; /2.8 = 70 K; 319/200 = 1.6 | 3807 K; 10089 K; 201 K; 72 K; 1.59 | Φ0²/(2π μ0 Λ kB) | yes |
| D-05 | "factor 4.5" between 140–320 and 70–200 K | 320/70 = 4.6 | — | yes, to rounding |
| D-08 | 4.83 (edge rows), 4.20 (diagonal), up to 11 with R_V | 4.83, 4.20, 10.6 | (3.189/3.10)/(2.125/9.98); (3.189/2.5)/(2.125/7.0); R_V = R□R_Pd/(R_Pd − R□) with R_Pd = 15.7 Ω | yes |
| D-09 | 560–1300 K | 560–1280 K | 4 × 140–320 | yes |
| E-01 | e²/16ħ = 1.52×10⁻⁵ S; 15.0 and 32.3 mK | 1.521×10⁻⁵ S; 15.0 and 32.3 mK | ε = e²R□/(16ħ × 0.01); × Tc | yes |
| E-02 | 0.9 and 0.4 mK; 1 − t = 2t/(2.65 ε0d(0)/kB) | 0.90 and 0.42 mK; formula needs T (K) not t: 1 − t = 2T/(2.65 ε0d(0)/kB) = 4.2×10⁻⁴ and 1.3×10⁻⁴ | kB T = ε0d(T)/2 (rederived from K_s = Φ0²/(2π²μ0Λ), kB T = πK_s/2) | numbers yes, formula as typed no: corrected |
| E-02 | sheet resistance under 0.2% of h/4e² | 0.15% at 10 Ω (h/4e² = 6453 Ω) | 10/6453 | yes |
| E-03 | ratios of about 55 and 8 at ε = 0.035 (read); medians about 40 and 7 (read) | σ_AL = 4.35×10⁻⁴ S: 55 and 8.3 for the read values 2.4×10⁻² and 3.6×10⁻³ S | Δσ/σ_AL | yes (medians not recomputable: figure reading) |
| F-01 | r = 1.2×10⁻⁴; ln³ ≈ 553; δTc/Tc ≈ 1.1%, up to 3% | r = 1.23×10⁻⁴; ln = 8.19, ln³ = 549; 1.13%; 3.2% with ×2.8 | (r/6) ln³(ħ/kB Tc τ), τ = 10⁻¹⁵ s | yes (553 → 549) |
| F-02 | 1.0 K, 0.6 K; η = 0.319, 0.425; ln(1.13·380/5.4) = 4.376 | 1.03, 0.60 K; 0.319, 0.425; 4.376 | Eq. (7) | yes |
| F-02, ref_6 | N_Pd/N_V = 0.96; γ 6% above | (9.42/8.85)/(9.26/8.34) = 0.96 (molar volumes from standard densities, recalled); 9.82/9.26 = 1.060 | — | yes (inputs recalled, not opened) |
| F-03 | ξS = 14.3 nm; d_V/ξS = 0.85, 0.64 | 14.27, 14.15 nm; 0.855, 0.636 | (2/π) ξ(0) | yes |
| F-04 | 2.68 K (90 Å), 2.16 K (75 Å) at η = 0.32; 1.6, 1.2, 0.9 K at η = 0.43; d0 = 50, 55 Å; 2.4 K; 0.58 K | 2.676, 2.165 K; 1.58, 1.14, 0.89 (η = 0.425: 1.60, 1.16, 0.91); 49.9, 54.6 Å; 2.403 K; 0.60 K | Eq. (7); Tc = Tc0(1 − d0/d_V) | yes |
| F-04 | ±1 Å of d_V or d_Pd changes the 90 Å prediction by under 0.1 K | 2.615–2.757 K, i.e. at most ±0.08 K | Eq. (7) with d_V = 89, 91 and d_Pd = 45–49 Å | yes |
| F-05 | Tc0 = 4.4 K for η = 0.32; ΔV/V = 0.6% (difference 0.67%); 1 GPa; 0.09 K; ratio 10 | Tc0 = 4.427 K; 0.60%; 0.94 GPa; 0.094 K; 10.3 | solve Eq. (7) for Tc0; 157 GPa × 0.006 × 0.1 K/GPa | difference 0.67 no: 0.60 (block corrected); the rest yes |
| F-06 | ordering exact; p = 2/120 = 0.017 | monotone for all 5; 0.0167 | excess c against RRR | yes |
| F-08 | ρ ratio 2.37 (74% of the increase); 5.4 with the Pd bound | 2.37; 73.8%; 5.2 (R_V from 15.7 Ω; the paper's 5.4 uses 0.1 mA values within 6%) | (R□ d)90/(R□ d)122 | yes |
| F-09 | d* = 13.3 and 6.3 nm; 1.09 and 0.70 d_V; 16.2 and 9.0 nm (diagonal) | 13.30, 6.30; 1.09, 0.70; 16.21, 9.00 | 1/(R□ e² D N_V), N_V = 1.77×10⁴⁸ J⁻¹m⁻³ (3γ/(π²kB²) with the molar volume of V, recalled: 1.771×10⁴⁸) | yes |
| F-12 | 2.7 times Al | 2.66 | 3.189/1.2 (1.2 K recalled, not opened) | yes |
| G-06 (added here) | H1/H50 ≈ 0.51 (90 Å) against 0.93–0.94 (122 Å) | 0.51; 0.93–0.94 | 1 − S × width/H50 with the paper's widths | new number, used in the G-06 block |
| G-07 | gap ratio 4.5 (0.82 and 0.18 meV) | 0.82 and 0.18 meV, ratio 4.5 | 1.764 kB Tc | yes (Al value recalled) |
| 06 Summary (draft) | "about 40 values were recomputed and all agreed" | cannot be reproduced as a count; the figures above show 8 intermediate figures to correct | — | no: replaced by a statement without a count |

Figure readings listed in the blocks (Figs. 2–6) were not re-read: no Critical or Major finding rests on one.

## 3. Quotations

- All 48 claim texts of the registry were matched against the paper's text: by `build_claims.py` (32 exact, 15 as words only, 1 not found after the F-02 trim), and again by a per-page match with all non-alphanumeric characters dropped, which found every claim text on the PDF page its location names. D-08 is the only text that crosses a page (pp. 7–8, matched in the reading-order text). E-02 ("BerezinskiiKosterlitz" in the raw text) is verbatim: the layout text shows "Berezinskii-" with its hyphen at the line end, so it matches by hand. The other 15 "words only" warnings are symbols and subscripts (µ0H50, ξ(0), Å) and all matched in the per-page check.
- Locations: D-06 said "S5, p. 13"; the sentence is on p. 12 (corrected). The Phase 0 page map said references pp. 8–11 and supplement pp. 12–14; the PDF has the references on pp. 8–10 and the supplement on pp. 11–14, which is what the arXiv comment "10 pages ... 4 pages supplemental" says (corrected in 00_extraction.md; the draft's cosmetic item "10 + 4 against 11 + 3" was wrong and was removed from the synthesis). All other "p. n" locations of the registry were checked and are right.
- F-02's claim text was 63 words (limit 60): trimmed with an ellipsis to the core of the claim.
- Every double-quoted string of three or more words in the phase files was searched in the paper text. Not verbatim, now corrected: C-06 block and synthesis ("no correlation is found" for "No such correlation is found"), F-03 block ("depends on" for "depend on"), two paraphrases in quotation marks in the Phase 1 triage table. The remaining strings not found in the paper are quotations from sources (checked in section 1), D-08's text across the page break, and fragments produced by unpaired quotation marks.
- F-03 block said "The abstract and conclusions say 'with about one third of the Cooper-limit coupling'": only the conclusions (p. 8) say it. Corrected.
- Two summaries of 41 words (C-06, G-03) were shortened to the 40-word limit.
- Source quotations in `citations.json`: the 17 entries that carry a quotation (C-001 to C-016 and C-022) were searched in the OpenAlex and Crossref abstract text with LaTeX markup removed; all 17 are found as now written. Two needed repair: C-003 (the ellipsis dropped the system) and C-008 (cut off after "(5.379"); the others were found as given in Phase 3 (C-006, C-007, C-010, C-012 only once the LaTeX markup in the record is stripped). Quotations of the paper not matched: none that belong to a Critical or Major finding (there is none).

## 4. Consistency

- The drafted synthesis table and the blocks had the same counts by verdict (38 Supported, 7 Partially Supported, 3 Cannot Evaluate); the per-claim comparison was made after the corrections below: `claims.json` (built by `build_claims.py --write` from the registry and the blocks) and Appendix A of the synthesis agree for all 48 claims on tier, verdict, severity and confidence. After the corrections the counts are 39 Supported, 6 Partially Supported, 3 Cannot Evaluate; 39 without severity, 9 Minor.
- Differences found between phase files: `ref_22.md` said the source "feeds the Partially Supported verdict on D-03" and `ref_1.md` said F-07 was "Partially Supported", but both claims are Supported and Cannot Evaluate in their blocks: corrected. The synthesis said that the abstract and the conclusion do not carry the limits of the Arrhenius analysis; the conclusion does say "apparent activation energies of 140–320 K at 1 mA": corrected. `05_methods.md` said "No verdict changed": amended to refer to this log. The synthesis' reference section (13 sources "read", 5 "could not be read") did not match `citations.json`: rewritten from it.
- `claims.json` `basis` and `depends_on` come from the blocks and the registry; the validator accepts them.

## 5. Defence pass

There is no Critical or Major finding. The pass was applied to every claim judged Partially Supported or Cannot Evaluate and to every headline claim (all Supported). A headline claim judged Partially Supported would be Major and an Unsupported one Critical (the script's rule); none is.

| Finding | Strongest reply for the authors, or strongest objection to a Supported headline claim | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 (Cannot Evaluate, Minor) | The thesis shows the oscillations; the sentence says "evidence", not proof, and c(122 Å) equals the elastic value within 0.002 Å, consistent with coherence | yes, A-05 block (indirect support from A-03, A-04) | none: the source could not be read, which is the rubric's test for Cannot Evaluate | Sec. IV, p. 7: "The in-plane lattice parameter was not measured, but ..." |
| C-03 (Partially Supported, Minor) | "As expected for flux flow" is qualitative on purpose: the upper half widens with field, as Bardeen–Stephen flux flow does; no law is claimed | yes, C-03 block (steeper than the linear law) | none; the block's comparison was made precise (the reference field for Hc2 is ambiguous; either choice gives a non-linear shape) | Sec. III B, p. 4 (the sentence itself) |
| C-06 (Partially Supported, Minor) | S4 gives g for both interpolations and shows that the g needed for the 90 Å film (−0.10 T/K²) is excluded in the 122 Å film; "such a correlation" means one of that size; the limit for the 90 Å film is stated | yes, C-06 block (7σ for ln R interpolation; opposite sign; small) | none; quotation and summary corrected | S4, p. 12: "With the difference between the two films, g = −0.10 T/K², the lower half of the 122 Å film would narrow to about a third of its zero-field width at 0.27 T" |
| D-05 (Partially Supported, Minor) | The claim says only "same order"; the ranges overlap (140–200 K); the prefactor is declared "of the order of" | yes, D-05 block | none. I considered Supported: kept Partially Supported because the estimate itself rests on a prefactor from sources that stay unverified (C-027, C-028); the narrower statement that is established is now written out in the block | S5, p. 12: "of the order of ε0d/16π [S7, S9]" |
| D-09 (Partially Supported, Minor) | "Agrees with" is qualitative; the paper makes no quantitative prediction and does not say the agreement discriminates | partly: the block conceded the agreement but said "not a test" | **verdict raised to Supported (none, Medium)**: the claim as worded holds (D-08, C-01, C-02 are Supported), the Partially Supported verdict gave no narrower statement as the rubric requires, and the D-03 block applies the same standard to "consistent with"; that it is not a test stays in the reasoning, the confidence and the synthesis caveat (f) | Sec. III C, p. 5: "which agrees with the weak field-induced broadening of its tail" |
| E-04 (Partially Supported, Minor) | The paper calls the attribution tentative and names the Maki–Thompson gap | yes, E-04 block | none: a limitation the paper states is at most Minor; the narrower statement (AL and BKT excluded; attribution by elimination) is in the block | Sec. III D, p. 6: "Our attribution remains tentative, because the inferred onset depends on the normal-state background and the Maki-Thompson contribution is not quantified." |
| F-05 (Partially Supported, Minor) | "We estimate"; the next sentences state that the biaxial response can differ | yes, F-05 block | none; the arithmetic of the block was corrected (0.60%, not 0.67%) | Sec. IV, p. 7: "The response to biaxial strain can differ from the hydrostatic one" |
| F-07 (Cannot Evaluate, Minor) | The thesis reports NRA on a film "of this series"; the claim is made on the series | yes, F-07 block (73 Å is not in Table I; measured films not stated to be analysed) | none | Sec. IV, p. 7: "in a 73 Å film of this series [1]" |
| F-11 (Partially Supported, Minor) | The conclusion repeats Sec. IV, where the baseline is stated | yes, F-11 block | none; the paper's own narrower wording is now quoted in the block and in the synthesis | Sec. IV, p. 7: "The measured Tc thus decreases faster with thickness than predicted for a constant coupling with the bulk Tc0." |
| G-05 (Cannot Evaluate, Minor) | A background citation for an attribution the paper calls tentative | yes | none (record found, source not opened) | Sec. III D, p. 6 |
| A-03 (headline, Supported, Medium) | Objection: c has no uncertainty, and the paper itself says similar films differ by up to 0.055 Å, more than the 0.021 Å excess | partly: A-03 block listed the alternatives but not that the excess is below the stated scatter | none for the verdict (the claim is a tabulated difference, and relaxation cannot give the sign); block, synthesis §2 and §9 now say "established as tabulated" and quote the 0.055 Å scatter | Sec. IV, p. 7: "Films of similar thickness in the same series differ in c by up to 0.055 Å [1], so the difference between the two superconducting films may be due to sample-to-sample scatter rather than to a thickness trend." |
| B-01 (headline, Supported, Medium) | Objection: the 90 Å value is an extrapolation from t > 0.9; the criterion spread of S is 15–35% | yes, B-01 block | none: the claim says "nearly", and Table II gives both extrapolations | Sec. III A, p. 3: "The 90 Å data cover only t > 0.9, where the two forms coincide." |
| C-01 (headline, Supported, Medium) | Objection: 49 mK steps against an 83 mK width; the ln R interpolation slope is 70 ± 9 mK/T | yes, C-01, C-02 blocks | none | S4, p. 12: "The lower half therefore widens weakly, by about 20 mK or less up to 0.27 T, with a size that depends on the interpolation" |
| C-04 (headline, Supported, High) | Objection: current-driven dissipation or a correlated S–Tc spread could produce the widening | yes, C-04 block: the claim is neutral between them ("cannot be described by a common shift") | none | Sec. III B, p. 4: "The lower half of this transition cannot be described by a common shift of Tc." |
| C-05 (headline, Supported, Medium) | Objection: one film each; sampling differs; many variables differ | yes, C-05 block (an 80 mK widening would have been resolved: 163 mK) | none | Sec. III B, p. 4 and Fig. 3c |
| D-01 (headline, Supported, Medium) | Objection: a straight line over 3–6 points does not identify Arrhenius | yes, D-01 block; recomputed here (1–9% departure) | none: the claim says "approximately" and describes the figure | Sec. III C, p. 5: "In Fig. 4(a), ln R is approximately linear in 1/T." |
| D-03 (headline, Supported, Medium) | Objection: at 1 mA the hop energy (8–23 K) is comparable to the barrier U0(1 − t) at the fitted temperatures (7–16 K), the response is outside Eq. (4), no I–V curve in field, and "consistent with" is satisfied by anything: too vague to test, hence Unsupported (Critical) | yes, D-03 block | none. Tested the vagueness point: a curved ln R(1/T), or a U0 that followed the shift-only value, would have been inconsistent, and the data show the measured U0 17–50% below it; so the claim is testable and holds as hedged. A Partially Supported verdict would be Major and was not found to be warranted: the limits are stated in the paper's text. The block's sentence that the conclusion carries none of them was wrong and was corrected | Sec. III C, p. 5: "The fitted U0 are apparent activation energies at this drive, outside the low-current regime of Eq. (4)." and Sec. V, p. 7: "apparent activation energies of 140–320 K at 1 mA" |
| D-08 (headline, Supported, Medium) | Objection: no λ or stiffness is measured; the Pd's superfluid weight is unknown | yes, D-08 block (two limits, 4.2–11) | none | S2, p. 11: "the two limits correspond to two assumptions about the proximitized Pd" |
| F-03 (headline, Supported, Medium) | Objection: one fitted parameter reproduces one point, so "would account for" tests nothing; Tc0 is assumed | yes, F-03 block | none: conditional wording, η = 0.32 disclosed in Sec. V; the block's statement that the abstract discloses it was wrong and was corrected | Sec. IV, p. 7: "These values depend on the assumed Tc0 of uncapped V." and Sec. V, p. 8: "with about one third of the Cooper-limit coupling" |
| F-04 (headline, Supported, Medium) | Objection: with a coupling that rises as d_V falls (η = 0.43) no extra suppression is needed | yes, F-04 and F-11 blocks (the claim is relative to a constant-η baseline) | none | Sec. IV, p. 7: "It can come from a coupling to the Pd that increases as the V layer becomes thinner, or from a lower Tc0 of the V layer itself." |
| G-06 (headline, Supported, Medium) | Objection: H50(0) is a T = 0 extrapolation that does not matter at 1.9 K and above (H50 differs by a factor of 4 there); two unpatterned films at 1 mA do not speak for electrodes | partly: the block argued from equal H50(0) | none for the verdict; block rewritten to rest on the measured relation of onset to H50 (H1/H50 0.51 against 0.93–0.94) | Sec. III B, p. 4 and Fig. 3c; scope: Sec. V, p. 8 ("For thin V electrodes") |

No headline claim changed verdict, so none changed severity. Severity of every Partially Supported and Cannot Evaluate claim re-rated on the rubric's tests alone: a caveat or clarification after which every conclusion stands, as Minor: unchanged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 said the WHH abstract gives "the dirty-limit form with spin effects" | Statement rewritten; the dirty-limit numbers recomputed here; C-001 `corrected` (error unsupported) | group_B.md, citations.json | B-01, B-02 | no |
| 2 | E-02 attributed to the abstract of [45] a claim it does not make | Now the reviewer's own estimate; C-016 `corrected` (unsupported) | group_E.md, citations.json | E-02 | no |
| 3 | E-02 formula typed with t where T (K) is needed | Formula and numbers rewritten (0.90 and 0.42 mK) | group_E.md | E-02 | no |
| 4 | F-03 said the abstract discloses η ("one third"); only the conclusions do. "depends" quotation | Corrected | group_F.md | F-03 | no |
| 5 | F-01 called the formula "recalled"; it is printed in S8 of the paper | Reworded; ln³ 553 → 549 | group_F.md | F-01 | no |
| 6 | Intermediate figures: volumes (−1.55, −0.88%), difference 0.67%, D-01 departures, D-02 percentages and S-sensitivity, D-03 7–17 K, D-05 factor 4.5 | Replaced by the recomputed values (section 2) | group_A.md, group_D.md, group_F.md, 06_synthesis.md | A-04, D-01, D-02, D-03, D-05, F-05 | no |
| 7 | Synthesis said the conclusion does not carry the limits of the Arrhenius analysis; "about 40 values ... all agreed" | Reworded; no count; mentions D-09 and the 0.055 Å scatter | 06_synthesis.md | D-03, A-03 | no |
| 8 | Cosmetic item "10 + 4 against 11 + 3 pages" was wrong (the PDF has 10 + 4); page map in Phase 0 wrong | Item removed; 00_extraction.md corrected | 06_synthesis.md, 00_extraction.md | — | no |
| 9 | "One cooldown described": the paper mentions none | "No repeat film or repeat cooldown mentioned" | 05_methods.md, 06_synthesis.md | C-05, G-06 | no |
| 10 | C-03: ratios 1.8 and 2 assume R = Rn at 2·H50; ambiguous | Alternative reference (H99) added; conclusion unchanged | group_C.md | C-03 | no |
| 11 | G-06 argued from equal H50(0), a T = 0 extrapolation | Rewritten on H1/H50 from the measured widths | group_G.md | G-06 | no |
| 12 | A-03 block did not weigh the paper's own 0.055 Å scatter | Added; §2 and §9 of the synthesis say "established as tabulated" | group_A.md, 06_synthesis.md | A-03 | no |
| 13 | D-09 Partially Supported without a narrower statement, inconsistent with D-03's standard | Verdict Supported, severity none, Medium | group_D.md, 06_synthesis.md, claims.json | D-09 | **yes: Partially Supported (Minor) → Supported** |
| 14 | B-04 High although R□ carries an 18–30% systematic uncertainty (S1) | Confidence Medium | group_B.md, 06_synthesis.md | B-04 | confidence only |
| 15 | F-12 High although the aluminium Tc is a recalled value, not opened | Confidence Medium; stated in block | group_F.md, 06_synthesis.md | F-12 | confidence only |
| 16 | Quotations not verbatim (C-06 "no correlation is found", Phase 1 triage); D-06 location p. 13; F-02 text 63 words; two 41-word summaries | Corrected; ellipsis in F-02 | group_C.md, group_G.md, 01_checklist_and_references.md, 02_claims_registry.md, 06_synthesis.md | C-06, D-06, F-02, G-03 | no |
| 17 | Stale verdict statements in reference files; truncated quotation of C-008 | ref_1.md, ref_22.md, ref_50.md corrected | 04_references | F-07, D-03, A-02 | no |
| 18 | citations.json: C-003 quote hid the system; C-008 quote cut; C-019 access `none` although a record exists; C-021 to C-023 `metadata` although abstracts were read; C-022 unverified although the abstract supports the statement; six sources the review states things about were missing | Corrected; C-024 to C-029 added; notes rewritten | citations.json | G-07, C-03, D-05, checklist | no |
| 19 | Section 6 and Appendix B of the synthesis did not match citations.json | Rewritten from it; header line stays `partial` | 06_synthesis.md | — | no |
| 20 | C-06 and G-03 summaries over 40 words | Shortened | group_C.md, group_G.md | C-06, G-03 | no |

Final sweep: after the corrections, a search of every phase file (00 to 06, 04_references, blocks and synthesis) for the wording of the two statements marked as errors ("dirty-limit form with spin effects", the attribution of "BKT close to mean-field" to [45]) and for the stale wording of items 5, 7, 8 and 9 found no remaining use. No source was removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Cooper-limit form of Eq. (7): F-02, F-03, F-04), C-012 (B-03), C-017 (F-01), C-018 (A-05, F-07; context of A-03, F-04), C-019 (G-05; E-04 in part), C-020 (F-02 inputs, F-09), C-021 (checklist P-25), C-023 (checklist P-29), C-024 (C-03), C-025 (G-07), C-026 to C-029 (D-04, D-05, D-06, E-02). None is behind a Critical or Major finding or a Contradicted verdict (there are none).
Changes of verdict: D-09 Partially Supported (Minor) → Supported. Changes of confidence: B-04 High → Medium; F-12 High → Medium. No severity change on a headline claim.
Not verified at all: the content of Ref. [1] (thesis), Ref. [49], textbook inputs (Kittel, Tinkham), the prefactor 1/16π and the room-temperature elastic constants of V; the aluminium Tc of 1.2 K and the molar volumes used in cross-checks are recalled values.
