# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review files, not the reasoning behind them; it read the paper and the supplement itself)
Web access: yes

## 1. Sources

Every source in `citations.json` (C-001 to C-015) was checked again. Records were re-run with `scripts/verify_citations.py` (15 of 15 match by first author, year and title). The text of C-001 to C-006 was re-read for every statement the review attaches to them (exponents, TN, defect-related component, 2D Heisenberg and XY-form statements, the 5 h lattice-speckle control, the Bouchaud and Pitard regimes, the neutron rotation and bond length, the Landau free energy of a ferromagnet), and each supporting quotation was matched against the source text. No misattribution, misdescription or non-existent source was found in the review's own citations. The only entries below are sources that stay short of full text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Kukreja et al., PRL 121, 177601 (2018) (record behind [49], [63]) | metadata | could not open beyond the record | none | stays unverified; the review uses it only for the record mismatch of [63] |
| C-008 | Götze and Sperl, PRE 66, 011405 (2002) (location cited for [62]) | metadata | could not open beyond the record | none | stays unverified; used only for the record mismatch of [62] |
| C-010 | Vale et al., JPCM 31, 185803 (2019) ([32]) | metadata | could not open beyond the record | none | stays unverified; used only to note a different compound |
| C-011 | Wilson et al., PRB 79, 184519 (2009) ([41]) | metadata | could not open beyond the record | none | stays unverified; used only to note a different compound |
| C-012 | Abeykoon et al., PRL 111, 096404 (2013) ([37]) | metadata | could not open beyond the record | none | stays unverified; the review does not rely on its content |
| C-013 | Zafar et al., PRR 8, L032024 (2026) ([38]) | abstract | opened; the abstract does not mention a c-axis anomaly at TN or a collective response | none | stays unverified (the paper's use of it is not confirmed); C-02 and ref_38 now say what the abstract covers |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (full text), C-009 (abstract), C-014 and C-015 (publisher corrections, full text) (9 sources).

Changes in access since Phase 6: C-009 (Dean et al., [50]) was opened at the abstract (https://www.nature.com/articles/nmat4641), which reports that 2D in-plane correlations recover in a few picoseconds and the 3D order in a few hundred picoseconds, as the paper says; E-14 was re-judged (section 6). C-014 and C-015 were opened in full: they concern misplaced figures and a figure label, not the statements the paper cites [43] and [36] for. C-013 was opened at the abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 | β1 = 0.25 ± 0.06 is 0.3σ from 0.231, 0.2σ from 0.26, 0.9σ from 0.195, 1.6σ from 0.345; 1.1σ from β2 = 0.36 ± 0.08 | 0.32, 0.17, 0.92, 1.58, 1.1 | 0.019/0.06; 0.010/0.06; 0.055/0.06; 0.095/0.06; 0.11/sqrt(0.06²+0.08²) | yes |
| B-07 | β2 = 0.36 ± 0.08 is 1.4σ from 0.25, 2σ from 0.195; 0.334 ± 0.007 is 1.6σ below 0.345 and 4.4σ below 0.365 | 1.4, 2.06, 1.57, 4.4 | 0.11/0.08; 0.165/0.08; 0.011/0.007; 0.031/0.007 | yes |
| B-03 | ± 0.03 K is about 1/150 of the 5 K spacing; 225 and 227 K differ by 67 times the stated error | 1/167; 67 | 5/0.03; 2/0.03 | corrected to "about 1/170" |
| B-04, D-04 | 2D weight 0.29 | 0.29 | read from the Fig. 2a legend | yes |
| B-07 | 150 K point of the (3 2 4̄) inset "about 0.2 below the curve" | about 0.14 (150 K) and 0.15 (175 K) | inset read at 600 dpi: point 0.865, curve about 1.0 at 150 K | corrected (B-07, 00_extraction) |
| C-03 | angle falls "1.8 deg over 120 K", gradually, starting nearer 280 K than 250 K | 163.4 deg at 245 to 270 K; 163.3 at 245 K, 162.4 at 215 K, 162.0 at 195 K, 161.8 at 160 K: about 1.4 deg between 250 and 195 K | inset read at 600 dpi | corrected (C-03, synthesis): the paper's "drops sharply" below about 250 K holds; "until 150 K" does not |
| C-04 | rise 0.002 Å, 0.1 %, about four times the scatter | 0.002/1.9625 = 0.10 %; 0.002/0.0005 = 4 | | yes |
| C-07, C-08 | 2β = 0.372 ± 0.044; 0.186 is 0.4σ from 0.195, 2.0σ from 0.231, 3.4σ from 0.26, about 7σ from 0.345 | 0.372 ± 0.044; 0.4, 2.05, 3.4, 7.2 | difference over sqrt(0.022² + σ_ref²) | yes |
| C-09 | 2β = 0.52 ± 0.22 | 0.516 ± 0.22 | | yes |
| D-02 | Δθ ∝ M^n with n = 1.5, 1.0 to 1.1, 1.9 to 2.1 | 1.49; 1.11 and 1.03; 1.91 and 2.07 | n = 2 × 0.186 / β_M for β_M = 0.25; 0.334 and 0.36; 0.195 and 0.18 | yes |
| D-03, D-04 | rotation 1.0σ from 0.25; 2σ or 2.1σ from 0.36; 6.7σ from 0.334 | 1.0; 2.1; 6.4 | 0.064/0.0639; 0.174/0.083; 0.148/sqrt(0.022²+0.007²) = 0.148/0.0231 | corrected 6.7σ to 6.4σ (D-03, D-04) |
| E-01 | baseline excess about 10 times the contrast at 200 K; baselines up to 8 % above 1 | 0.0847/0.0089 = 9.5; 8.5 % | SM Fig. 9: g2(1) = 1.0936, β = 0.0089, g2(∞) = 1.0847 (read at 130 dpi) | yes |
| E-05 | slow time at Q1 is 1.6 times the window | 2900/1800 = 1.61 | | yes |
| E-06 | fast Q2 and Q3 γ at most about 2σ above 1 | 1.27 and 1.33 with error bars of about 0.14 to 0.18 (Fig. 4j at 600 dpi): 1.9σ and 1.8σ | | yes |
| E-07 | ⟨γ⟩ = 1.81 | 1.812 | (2.45 + 1.27 + 1.33 + 1.52 + 1.66 + 2.15 + 1.95 + 1.97 + 1.72 + 2.10)/10 | yes |
| E-11 | at least eight times faster between 190 and 200 K | 1800/220 = 8.2 | | yes |
| E-11 | (3 2 4̄) intensity about 20 to 30 % of the 100 K value at 210 to 220 K | 17 to 28 % | inset: 0.4 and 0.25 against 1.45 | corrected to "17 to 28 %" |
| E-12 | ratios of 1.5 to 13 | 950/650 = 1.46; 2900/220 = 13.2 | | yes |
| E-13, F-07 | (1 2 0) at 200 and 205 K "at the noise level" | 205 K: noise level (SM Fig. 6h to 6j); 200 K: noisy ISFs with fitted exponents uncertain by 0.7 to 1.9 and plateaus above 1 (SM Fig. 6c to 6e) | SM Fig. 6 at 400 dpi | corrected (E-13, F-01, F-07, synthesis, 00_extraction) |
| E-01, I-2, methods | raw speckle contrast 0.3 to 1.2 % | raw g2(1) - 1 is 0.3 to 2 % in SM Figs. 7 and 8; the fitted contrast is 0.26 to 1.2 % in SM Fig. 9 | SM Figs. 7 to 9 at 130 dpi | corrected to "0.3 to 2 %" |
| F-07 | 100 K is 0.42 TN | 100/240 = 0.42 | | yes |
| B-10 | Pk2 FWHM 0.68 to 0.97 deg at 210 to 237 K, 7 points; SM profiles span about 0.25 deg | 7 points (210, 215, 220, 225, 230, 235, 237 K); SM Fig. 4a axis from -6.55 to -6.20 deg, profiles within -6.50 to -6.25 deg | Fig. 2b at 300 dpi; SM Fig. 4a | yes |
| C-09 | ordinate "Δ dc/dT" in Å/K with values 1.0 to 1.33; points above TN between 0.83 and 1.07; inset: 0.006 Å below the line at 200 K | as stated; line at about 25.8155 Å, data 25.8095 Å at 200 K | Fig. 3c at 300 dpi | yes |
| Group C, Fig. 3c | the inset data leave the fitted line "near 325 K" | the departure is visible from about 330 to 335 K | | within the reading uncertainty; not changed |

## 3. Quotations

All 56 claim texts were matched mechanically against `paper.txt` (`build_claims.py --paper`): 56 exact, 0 not found. Every other quotation in files 00 to 06 (about 190 quoted strings of four or more words) was matched mechanically against the paper, the supplement and the opened sources, after normalising whitespace, hyphenation and punctuation. The unmatched strings were looked at by hand: most were parsing artifacts of paired quotation marks, figure labels, a superscript or a minus sign (for example "5d − 2p", "I41 /acd"). Four were not verbatim and were corrected: "sharply until 150 K" (the paper has "untill", now quoted as printed in C-03 and the synthesis); "within 200 to 240 K" (the paper has "within the 200–240 K range", now quoted as printed); the scare quotes around "consistent with 2D XY h4" in a C-08 heading and around "same order of magnitude" in E-12, and around "decouples 2D and 3D" in ref_25, which were paraphrases and are no longer in quotation marks; and the Intro quotation in ref_24, which left out "(Fig. 1(e))" and now carries it. Locations were spot-checked against the PDF pages: p. 3 (two components), p. 4 (Table I, Eq. 3), p. 5 and 6 (Fig. 3, Table II, "Crucially"), p. 7 (Fig. 4), p. 8 ("highly suggestive rather than definitive"), p. 9 (Sec. V), p. 10 (Conclusions); the Conclusions sentences are on pp. 9 and 10 as stated.

## 4. Consistency

Checked with `build_claims.py` and by hand: verdict, severity and confidence of the 56 claims were compared between the blocks, the synthesis table (Appendix A) and `claims.json` (built from the registry and the blocks). Before this phase's changes they agreed. After the changes (E-14 and F-02) the blocks, the synthesis table and `claims.json` were brought into line, and the group summaries (E) and the headline table were rechecked: 29 Partially Supported, 13 Supported, 13 Unsupported, 0 Contradicted, 1 Cannot Evaluate; 22 Minor, 18 Major, 13 none, 2 Critical, 1 Cosmetic. All 9 headline claims follow the rubric's headline rule (the two Unsupported headline claims, F-07 and F-08, are Critical; the others are Partially Supported and Major).

## 5. Defence pass

All 20 Critical and Major findings were reviewed: for each, the strongest reply the authors could make from the paper, whether the review already answers it, and a re-rating on the rubric's tests alone.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-07 (Critical) | The abstract hedges ("suggest", "possible mechanism") and the paper shows static coupling plus critical-slowing-like dynamics. | yes, in F-07: the title and the Conclusions state the causal link without that hedge, the two-channel dynamics are at 0.42 TN, and no lattice dynamics is measured. | none; stays Critical | none lowers it: the hedge is in the abstract, not in the title. A narrower form exists, but it is a different claim (coexistence, not "driving"); the rubric's Major test (a headline claim narrowed or weakened that survives) would need the title to stay as a claim, and it does not |
| F-08 (Critical) | "Locked" is shown by the rotation anomaly (Fig. 3a) and the cited work; "dynamic" follows from critical scaling of the lattice response. | yes, in F-08 and I-1: both XPCS reflections are magnetic and no structural observable is time-resolved. | none; stays Critical | the static rotation anomaly (Sec. IV B 2, p. 6; Fig. 3a; Table II) and the cited locking [14, 20, 40] support only the static part; the claim is that dynamics were demonstrated by time-resolved measurements, and no passage shows that |
| B-04 | The fit follows Vale et al. [25]; Fig. 2a shows a good fit with small residuals. | yes (B-04: seven parameters, 8 points in the 2D-only range, [25] ascribes a sharp component to defects). | none | none lowers it; the authors' own text (p. 4 to 5) repeats the defect attribution |
| B-06 | β1 = 0.25 ± 0.06 is "close to" 2D XY; the paper writes "consistent with" and speculates on defects (B-11). | yes (0.9σ to 1.6σ from the competing classes). | none | none |
| B-07 | β2 is "within the standard limits"; 12 points. | yes (0.334 ± 0.007 is 4.4σ from 0.365 and 1.6σ from 0.345; earlier work finds 0.18 to 0.195). | none | none |
| C-06 | Fig. 3b inset shows two minima and the shaded "magneto-structural crossover" region; 210 K matches the fit crossing in Fig. 2a. | yes (single points on a 5 K grid; 210 K is itself a fit property). | none | the paper's own caption (Fig. 3b) calls 210 K "T3D" while the text calls 210 K "T2D-3D" and 225 K "T3D", which does not help the authors |
| C-09 | The ordinate is the magnetoelastic strain defined in the caption; the fit curve follows the data. | yes (units Å/K with values near 1; scatter above TN as large as the signal; exponent ± 0.11). | none | none |
| D-01 | The Landau relation is standard for the lowest-order coupling. | yes (SM Sec. II gives β = 1/2; the model was written for a ferromagnet in a field). | none | none |
| D-02 | The exponent 2β = 0.37 is twice the published 0.18 to 0.195. | yes (that agreement uses an exponent the paper did not measure; the paper's own 0.25, 0.33 to 0.36 give n of 1.0 to 1.5). | none | Table I and Table II (pp. 4 and 6) are the passages that show the mismatch |
| D-03 | The rotation exponent matches the literature order-parameter exponent doubled. | yes (kept at Partially Supported; the narrow form is stated in the block). | none | none |
| D-04 | The lattice exponent equals the 2D XY h4 value for the order parameter [25]. | yes (equal through the literature value, not the paper's decomposition). | none | none |
| E-01 | The paper states the choice ("taken to be unity for simplicity", p. 6), and SM Fig. 9 shows the baselines where they were reached. | yes. Rule 5 (a limitation the paper itself states is at most Minor "unless the paper's conclusions go on to ignore it") was considered: the conclusions use the 100 K slow-channel γ and τF (Fig. 4i, 4j; ⟨γ⟩ on p. 9) with no sensitivity shown, and the plateaus in SM Fig. 9 lie 0.2 to 8.5 % above 1, so the limitation is ignored downstream. | none | none lowers it |
| E-04 | The ROIs were chosen to follow the 2D and 3D components; the p. 8 text states the assignment is "suggestive". | yes (overlap of Pk1 and Pk2; no fraction per ROI). | none | p. 8 states the caveat but the same paragraph and Sec. V (p. 9) go on to treat the channel split as a separation of speckles; the caveat is not carried through |
| E-06 | γ > 1 holds in every fit; SM Fig. 11 repeats the (3 2 4̄) values. | yes (fast Q2 and Q3 at about 2σ; baseline assumed). | none | none |
| E-08 | Compressed exponents are standard evidence for collective dynamics; the paper cites [47, 49]. | yes (no stability control; Shpyrko et al. [48] show one). | none | none |
| E-11 | τF rises monotonically from 220 to 650 s toward T3D. | yes (four points, none above T3D, no exponent). | none | none |
| F-01 | The paper itself says the assignment "remains highly suggestive rather than definitive" (p. 8) and the Intro says "likely". | yes, and the review already quotes the caveat. Rule 5 was considered: Sec. V (p. 9) states "the separation of the underlying magnetic domains allows the distinct speckles associated with the quasi-2D and 3D like magnetic interactions", and the Discussion calls the timescales those of the "2D XY-like and 3D XY-like components", without the caveat, so the conclusions go on to ignore it. | none | none lowers it: the caveat is on p. 8, but the claim in Sec. V is unhedged |
| F-02 | The sentence says "possible originating"; the Conclusions mark it as a hypothesis. | partly: the block noted that "possible" marks speculation. | severity lowered from Major to Minor | Conclusions, p. 10: "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements ..." is already worded as a possibility; once the caveat that no lattice or domain-wall observable was measured is added, every conclusion stands as written. The compressed-exponent reading it leans on is judged in E-08 (Major) |
| F-03 | Eq. (4) is a correct first-order linear-response result and says "Within this perturbative framework" (p. 9). | yes (no decay time or exponent in Eq. 4; it is not connected to the XPCS observable). | none | none; "rigorous theoretical foundation for interpreting the dynamics" is not hedged |
| F-04 | The next clause says independent pathways give γ < 1; the g > 0 jammed network is a qualitative argument. | yes (the "mathematically restricting" wording is not derived). | none | none |
| F-06 | The sentence is hedged ("suggest", "possible mechanism") (Abstract). | yes (blocked by D-04, F-01, F-02). Rule 5 was considered: the hedge is in the claim, and the Conclusions then go on to "demonstrate" (F-08) and to present the heterogeneity as "indicative of cooperative spin–lattice relaxation dynamics" (p. 9 to 10); a headline that is only Partially Supported is Major by the headline rule. | none | none |

Severity changes in this pass: F-02 Major to Minor (above). No other severity or verdict was changed by the defence pass; every other Major or Critical stays on the rubric's tests (a headline claim or a substantial conclusion must be narrowed or given the evidence it lacks).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-14 was Cannot Evaluate because [50] had been reached at record level only. | The abstract of [50] was opened in this phase (C-009): it reports 2D in-plane correlations recovering in a few picoseconds and 3D order in a few hundred picoseconds, as the paper says, after photo-excitation. E-14 is re-judged Partially Supported, Minor, Medium: the citation is accurate, but it supports only the direction (2D faster than 3D) in a different regime, so it is not independent evidence for the channel assignment (F-01). | 03_scrutiny/group_E.md, group_F.md (literature line), group_G.md (header), 04_references/ref_50.md, 06_synthesis.md, claims.json, citations.json | E-14 | yes: Cannot Evaluate to Partially Supported (Low to Medium confidence) |
| 2 | F-02 rated Major although the sentence is hedged ("possible"). | Severity lowered to Minor (defence pass, section 5). | 03_scrutiny/group_F.md, 06_synthesis.md, claims.json | F-02 | no (Unsupported stays); severity Major to Minor |
| 3 | C-03 described the Ir-O-Ir angle as falling gradually from 280 K, by 1.8 deg over 120 K. The inset (read at 600 dpi) shows a plateau at 163.4 deg from 245 to 270 K, a steep fall from 245 K, and a flat tail below about 195 K. | Evidence, strongest reading and summary rewritten: about 1.4 deg between 250 and 195 K; "drops sharply" below about 250 K holds, "until 150 K" does not (the plot ends at 160 K and is nearly flat below 195 K). Verdict stays Partially Supported, Minor. | 03_scrutiny/group_C.md, 06_synthesis.md | C-03 | no |
| 4 | The (1 2 0) dynamics at 200 and 205 K were called "at the noise level". At 205 K that is right; at 200 K SM Fig. 6c to 6e show noisy ISFs with fitted two-component parameters (exponents uncertain by 0.7 to 1.9, plateaus above 1). | Worded as such in E-13, F-01, F-07, the synthesis (I-1) and the extraction; the paper itself says the fits are less reliable above 200 K (p. 8). Conclusions unchanged. | 03_scrutiny/group_E.md, group_F.md, 06_synthesis.md, 00_extraction.md | E-13, F-01, F-07 | no |
| 5 | 150 K point of the (3 2 4̄) inset "about 0.2 below the curve". | "about 0.14 (150 K) and 0.15 (175 K) below the curve, ± 0.03". | 03_scrutiny/group_B.md, 00_extraction.md | B-07 | no |
| 6 | "6.7σ" for the rotation exponent against 0.334 ± 0.007, which used one error only; the review uses combined errors elsewhere. | 6.4σ. | 03_scrutiny/group_D.md | D-03, D-04 | no |
| 7 | ± 0.03 K was called about 1/150 of the 5 K spacing. | "about 1/170". | 03_scrutiny/group_B.md | B-03 | no |
| 8 | Speckle contrast "0.3 to 1.2 %" for all of SM Figs. 7 to 9; raw g2(1) - 1 reaches 2 % in SM Fig. 8. | "0.3 to 2 %" with the two measures named. | 00_extraction.md, 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md | E-01, E-06 (context only) | no |
| 9 | (3 2 4̄) intensity "about 20 to 30 %" of the 100 K value at 210 to 220 K. | "17 to 28 %". | 03_scrutiny/group_E.md | E-11 | no |
| 10 | Non-verbatim quotations and scare quotes (section 3). | Quoted as printed, or taken out of quotation marks. | 03_scrutiny/group_C.md, group_E.md, 04_references/ref_24.md, ref_25.md, 06_synthesis.md | C-02, C-03, C-08, E-12 | no |
| 11 | [38] (Zafar et al.) and the publisher corrections to [43] and [36] had been left at record level. | Abstract of [38] read: it does not mention a c-axis anomaly or a collective response, so the paper's use stays unconfirmed (C-02 and ref_38 say so). Both corrections read: figure placement and a figure label; ref entries in Phase 1 updated. | 03_scrutiny/group_C.md, 04_references/ref_38.md, 01_checklist_and_references.md, 06_synthesis.md | C-02 | no |
| 12 | The synthesis header called the citation verification provisional; Appendix B and C were Phase 6 states. | Header, Section 6, Appendix B (final statuses) and Appendix C updated. | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; there is no source with an error in this review. The statements "not read" about [50] and "record only" about the publisher corrections were removed or rewritten wherever they appeared (searched: 01, 03, 04, 06).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Kukreja et al.; the record behind refs. [49] and [63]; the review's statement that [63] cannot be matched to its own article), C-008 (the record at the location cited for [62]), C-010 (ref. [32] concerns Sr3Ir2O7), C-011 (ref. [41] concerns an iron pnictide), C-012 (ref. [37]), C-013 (ref. [38], abstract only; the paper's use of it for the c-axis anomaly is not confirmed). These are statements about the paper's own reference list in the minor points and in C-02; no Contradicted verdict or Critical severity rests on an unverified source (F-07 and F-08 rest on the paper's own text and figures).
