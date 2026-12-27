# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files and the review folder but not the reasoning that produced them. Every outside source was re-fetched from arXiv in this run (PDF, full text) into a new folder and read by the checker; none was taken from the earlier download folder. Figure values that a Major or Contradicted verdict rests on were re-read from fresh 300 dpi crops of the paper's PDF.

## 1. Sources

Mechanical record lookup (`verify_citations.py` on `citations.json`): 6 match, 2 mismatch. The two mismatches (C-001 and C-006) are the year only: the arXiv posting year (2018 and 2020) against the journal year (2019 and 2021) that the reference gives. The arXiv listings for both carry the journal references PRL 122, 247001 (2019) and PRX 11, 031068 (2021), as the review cites them. C-008 matched on the DOI record (record only).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Weitzel et al., PRL 131, 186002 (2023), arXiv:2303.10639 | full_text | error | unsupported | The review said the source has no field-dependent data and reports no WAL/WL-to-SF crossover (`ref_24.md`, G-08, synthesis §6). Both statements were wrong: the source has magnetoresistance (Fig. 4, Fig. S9), and its supplement (Eq. S.11, Fig. S7) fits G(T) with AL and MT terms plus weak-localisation and interaction corrections, "responsible for the resistance maximum above Tc0". It has no WAL and no magnetoconductance crossover. G-08's description corrected to "supports in part"; confidence High → Medium; status corrected. |
| C-008 | Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) | metadata | could not open (record only) | none | Stays unverified. The HLN sign and size of the prefactor were checked against C-004 (opened). No Critical or Contradicted rests on it. |

Valid: C-001, C-003, C-004, C-005, C-006, C-007 (6 sources). Checks behind them:

- C-001 (Zhao et al.): the introduction says the reversal "has been attributed to superconducting fluctuations (SF) for T > Tc … and vortex contributions for T < Tc", normal-state Hall density from R_xy at T ≥ 100 K, reversal region "both above and below Tc in all samples" (thin flakes). Matches `ref_52.md`. Supports in part for the paper's sentence, as the review says.
- C-003 (Venditti et al.): "In order to see BKT physics one should then verify that Λ is of the order of the sample size"; Λ ≈ 2.6 mm for an NbN sample of about 8 mm; in LTO/STO the non-linear regime "connects smoothly" to the linear one; Tca ≃ 1.1 Tc (NbN) and 1.8 Tc (LTO/STO). J_s formula checked (see §2). One paraphrase in `ref_41.md` ("requires 'the Pearl length exceeds the sample size'") did not match the source's wording; corrected to the verbatim phrase.
- C-004 (Lu, Shi, Shen): Eq. (9) is Δσ = Σ α_i e²/(πh)[Ψ(…) − ln(…)] and "α0 = 0, α1 = −1/2, one predicts WAL with a prefactor −1/2". So the review's convention is right: with the bracket [Ψ − ln], WAL has α = −1/2.
- C-005 (Yadav et al.): abstract quotation checked; WL gives the negative MR, SF the positive MR just above Tc; individual coefficients compared in its Fig. 5.
- C-006 (He et al.): Tc = 66 K, p = 0.22–0.24; "extended critical region up to 20 K above Tc"; spectral gap indiscernible "around 86 K"; resistivity used for Tc and c-axis anisotropy. Matches `ref_25.md`.
- C-007 (Zareapour et al.): record correct; a search for correlation, Fermi surface and anisotropy finds only the Andreev-spectroscopy model and reference titles. The review's statement that the source does not support the BSCCO-properties sentence is right.

## 2. Numbers

Calculations are done from the paper's printed equations and parameters with Python (digamma by series). Figure values were read from fresh 300 dpi crops.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | D = 3.4 × 10⁻⁵–10⁻⁴ m²/s for B_c2 = 50–150 T; 10⁻⁶ ↔ 5 × 10³ T | 3.37 × 10⁻⁵–1.01 × 10⁻⁴; 5057 T | Eq. 13: D = π k_B Tc/(2γ e B_c2) = 5.057 × 10⁻³ V / B_c2, Tc = 66.5 K, γ = 1.78 | agrees |
| C-04, I-1 | ℓφ ≤ 200 nm under the bounds; 278 nm needs τφ ≈ 7.7 × 10⁻¹⁰ s (1.9×) | 200.0 nm; 7.73 × 10⁻¹⁰ s; 1.93× | √(10⁻⁴ × 4 × 10⁻¹⁰) = 2.0 × 10⁻⁷ m; (277.81 nm)²/10⁻⁴ m²/s; label 277.81 nm re-read in Fig. 2b | agrees |
| C-03 | D = 2 × 10⁻⁵ m²/s at 78 K | 1.96 × 10⁻⁵ | (28 nm)²/(4 × 10⁻¹¹ s) | agrees |
| D-02, D-03, I-2 (sign of Eq. 9) | ΔG(0.8 T) = +6.8, +2.8, +0.86 µS from printed parameters; plotted −6.7, −2.65, −0.78 µS | +6.76, +2.84, +0.86 µS; plotted values re-read from Fig. 2e–g: −6.7, −2.65, −0.78 | Eq. 9 = α′(e²/πh)[Ψ(½ + x) − ln x], x = ħ/(4eBℓφ²), parameters (3.76, 21.9 nm), (0.85, 27.5 nm), (0.15, 34.8 nm); sign convention fixed by C-004 Eq. 9 | agrees: printed Eq. 9 gives the opposite sign to the data for positive α′ |
| D-03 | ℓφ ∝ T^2.5 between 82 and 90 K; α′ varies 5.7× | 2.53; 5.67 | ln(34.8/27.5)/ln(90/82); 0.85/0.15 | agrees |
| D-03 | B_φ = 0.34, 0.22, 0.14 T | 0.343, 0.218, 0.136 T | ħ/(4eℓφ²) | agrees |
| C-05, I-1 | R(68 K) = 42 ± 6 Ω; R_N = 246 Ω; G = 5.9 G_N (5.1–6.9); ΔG(0.8 T) = −11.5 mS = 48 % of G | R(68 K) = 41.5 Ω (marker centroid, Fig. S3b, ±6 Ω reading); R_N = 193.89 + 0.7606 × 68 = 245.6 Ω; G/G_N = 5.9; ΔG(0.8 T) = −11.5 mS (Fig. 2b); 11.5/24.1 = 48 % | 1/41.5 Ω = 24.1 mS | agrees |
| C-05 (added in Phase 7) | single-sheet AL excess about 0.7 mS at ε = 0.021; about 20 bilayers give the observed order | 0.73 mS; 22.7 bilayers (35 nm/1.54 nm) give 16.6 mS against an observed excess of 19.8 mS (L/W = 1 assumed) | e²/(16ħ ln(68/66.6)) | new: the review's "not a small correction" was softened (see §6, row 3) |
| D-01–D-09, F-04 | T/Tc labels 1.195, 1.233, 1.353, 1.021; B18 1.18–1.44 | 80/1.195 = 66.9; 82/1.233 = 66.5; 90/1.353 = 66.5; 68/1.021 = 66.6 K; 90/76.19 = 1.18, 100/76.19 = 1.31, 110/76.19 = 1.444 | quotient | agrees (the Tc implied for 80 K is 0.4 K higher, as C-01 says) |
| F-04, F-02 | R_xy zero crossing 77 ± 1.5 K; WAL band 80–90 K | zero crossing 77.7 K (dark-blue and dark-red ±1.7 T curves cross at x = 770–771 px; ticks 35, 65, 95 K at 587, 716, 845 px: 4.3 px/K); band edges 80.1 and 90.2 K (Fig. 2h) | pixel analysis of 300 dpi crops; data spacing about 2.4 K | agrees; but the 2–3 K gap is at the data spacing, so the F-04 verdict was changed |
| F-02 | R/R_N ≈ 0.8 at 77 K; T/Tc = 1.16 | R(77 K) ≈ 210 Ω (Fig. 2h) against R_N = 252 Ω: 0.83; 77/66.5 = 1.158 | linear background | agrees |
| B-01 | Tc 1.8 K below the lowest fitted point; τφ 2.1× its bound; ln T changes by 0.12 against a logarithm of about 10 | 1.81 K; 2.06×; ln(88/78) = 0.120; ln(k_B T τφ/ħ) = 10.0 at T = 83 K, τφ = 2.06 × 10⁻⁹ s | arithmetic | agrees |
| G-01, I-4 | Λ = 2.3–5 µm for λ = 0.2–0.3 µm, d = 35 nm; λ = 4 µm for Λ = 1 mm; T_J ≈ 3.8 × 10³ K; 160 K for 1.5 nm; λ_eff ≈ 3 µm for T_BKT = 39.9 K | 2.3–5.1 µm; 4.2 µm; 3815 K; 163 K; 2.93 µm | Λ = 2λ²/d; k_B T_J = Φ0² d/(8π µ0 λ²), identical to (π/2)J_s with J_s = ħ² d/(4 µ0 e² λ²) (C-003 gives J_s = ħ² c² d/16π e² λ² in Gaussian units) | agrees (λ is a recalled value, marked so in the review) |
| A-01 | c ≈ 30.8–30.9 Å; d(119) ≈ 2.56 Å | d(2θ = 23°) = 3.863 Å → c = 30.9 Å; d(29°) → 30.8 Å; d(35°) = 2.561 Å; d(119) from a = 5.4, c = 30.8 Å: 2.548 Å | Bragg, Cu Kα 1.5406 Å | agrees |
| E-06 | residual about 0.05 µS = 2 % of 2.65 µS | 0.05/2.65 = 1.9 % (Fig. S6b peak 0.049 µS) | | agrees |
| D-07 | ΔG/G = 2 × 10⁻⁴ at 90 K | G(90 K) ≈ 193.89 + 0.7606 × 90 = 262 Ω → 3.8 mS; 0.78 µS/3.8 mS = 2.0 × 10⁻⁴ | | agrees |
| B-06, B-07 | 0.8 K difference; 0.1 K with the SI value | 66.85 − 66.06 = 0.79 K; 66.15 − 66.06 = 0.09 K | | agrees |
| E-04 | T/Tc windows 1.20–1.35 and 1.31–1.44 | 80/66.5 = 1.20, 90/66.5 = 1.35; 100/76.19 = 1.31, 110/76.19 = 1.44 | | agrees |

Figures re-read at 300 dpi: Fig. 2b–g labels and curves, Fig. 2h bands, Fig. 3b zero crossing, Fig. S3b (R at 68 K), Fig. S6b (residual), Fig. S2a and S2f (110 K panel, α = 0.58; ΔG ≈ −48 mS at 1 T, axis in mS). No stated value was found wrong. One value the review did not use turned up: Fig. S2a gives α = 0.58 at 110 K for B18, near the single-channel ½; the review had listed the value in D-01 but not weighed it in D-06 and I-2, and now does.

## 3. Quotations

`build_claims.py` matched 51 of 52 claim texts exactly; D-02 matched only with numbers and symbols ignored, and was compared by hand (the text agrees with the paper's p. 5 sentence; the symbols α′ and [Fig. 2(e)] are as printed). D-02 is Minor and not Contradicted.

All Major and Contradicted claim texts matched exactly. In addition, every double-quoted string of four or more words in files 03 to 06 was tested against the paper's text. Not matched, and what was done:

- Not verbatim in the synthesis, corrected: "at most subordinate" (paper: "at most a subordinate"), "WAL emerges only with SF" (paper: "emerges only in conjunction with superconducting fluctuations"), "confirming a BKT transition" (the synthesis now quotes "further confirming the occurrence of a BKT transition").
- Not verbatim in a block, corrected: C-04 quoted "indicating long-range phase coherence" (paper: "indicating the development of long-range phase coherence").
- Block headings with abbreviated or paraphrased text inside quotation marks (B-04, D-03, D-05, D-06, E-03, G-04): the wording is the paper's with "WAL" for "weak antilocalization (WAL)" or a shortened clause. The claim text under each heading is verbatim. Left as they are.
- Table S1 rows quoted in G-06 ("Heine et al. 1999, single crystal, magnetoresistance, suppressed superconducting fluctuations" and the Latyshev row): these join the cells of one table row, which the text extraction splits across lines; the cells were checked against the extraction.
- "Central Inferences and Figures" (synthesis header) comes from the arXiv listing, not from the paper.
- Quotations from outside sources: all verified in §1; two paraphrases found and fixed (C-003 Pearl-length wording; C-002 description).

## 4. Consistency

Appendix A of the synthesis, the scrutiny blocks and `claims.json` agree for all 52 claims on verdict, severity, confidence and tier (compared by script, after the changes in §6; none differed before them). Every Major claim appears in exactly one issue heading of section 3 (I-1: B-03, C-05, G-03; I-2: D-03, D-06, D-07, D-09, G-04; I-3: D-08, E-03; I-4: G-01; 11 Major claims in all, after the lowering of E-04 in §6). The headline rule holds: the five headline claims are B-09 (Supported), C-05, D-06, G-03, G-04 (Partially Supported, Major, none Critical). Counts after the changes: 8 Supported, 25 Partially Supported, 13 Unsupported, 6 Contradicted; 11 Major, 32 Minor, 1 Cosmetic, 8 no severity; the group summaries of groups E and F were updated to match.

Number differences found between issue text and blocks: none beyond those corrected in §6.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | The 78–88 K window is fitted with physical constraints, the same SF model reproduces the MC of B18 at 90–100 K (SI Fig. S2b–e), and the amplitudes are declared phenomenological (p. 3). | yes, I-1 and B-03 (about 4 shape parameters on 11 points; background and inhomogeneity untested) | none | — |
| C-05 (headline, Major) | Gaussian AL+MT with the diffusion constant bound by B_c2 reproduces the MC at 68, 72, 78 K with parameters inside the stated bounds; the 5.9 G_N at 68 K is what 2D AL gives at ε = 0.02 for a film of about 20 bilayers. | in part: the review called the size "not a small correction" without checking the plane count | answered with evidence: Phase 7 estimate (§2) shows the size is not inconsistent with AL for about 20 bilayers; wording softened in C-05 and I-1 to "edge of the Gaussian regime, plane count and geometry not given". The Major rating stands on the free parameters (C, Tc, D, τφ), the unreported C and untested alternatives, not on the size | — |
| D-03 (Major) | α′ is below unity as the paper says (p. 5); the maxima are fitted well; "WAL-like" is defined as the functional form (p. 5). | yes, I-2 (α′ varies 5.7×, wrong sign in Eq. 9, ℓφ rises with T, ℓφ ≈ t). B18's α = 0.58 at 110 K (Fig. S2a) was not weighed | answered with evidence: added to D-06 and I-2; one isotherm with no ℓφ cannot show a stable α, so the rating stands | — |
| D-06 (headline, Major) | The cusp at 82–90 K is described by HLN better than −aB² (p. 5), and the label "WAL-like" claims only the functional form (p. 5). | yes, I-2 and D-06: the verdict is already Partially Supported at the narrower statement | none | — |
| D-07 (Major) | In 80–90 K the MC is well described by HLN and SF are said to be absent. | yes, I-2/I-3 | none | — |
| D-08 (Major) | The SF fit fails at 80 K for B08D and above 100 K for B18 (SI p. 12: "Above 100 K … superconducting fluctuations are absent"); the SF contribution falls as a power or logarithm of ε. | yes, I-3 (boundary set by the fit, differs between samples, tension with C-006) | none | — |
| D-09 (Major) | BSCCO is a stack of weakly coupled bilayers, so 2D forms hold whatever the film thickness. | no: the review compared ℓφ with t only | answered with evidence: added to D-09. The paper does not make the layering argument (its grounds are ℓφ ≫ t and BKT, p. 4) and describes its TEM as "polycrystalline ordering" and "predominantly oriented along the (119)" (p. 2), so the rating stays Major (medium confidence); the point is a recollection-based criterion (ℓφ > t, unverified in the review) and could reasonably be rated Minor | — |
| E-03 (Major) | The control B59g shows WL, not WAL, and is non-superconducting; Table S3 says "no WAL like cusp in MC" (p. 19). | yes, I-3 (different film, 2 K, outside the window) | none | — |
| E-04 (Major) | The sentence is about the evolution of the transport mechanisms, which is the same sequence in both samples; the sample differences are printed in SI p. 12 and Table S3 (p. 19); the abstract calls the quantum-interference role "non-universal". | no | severity lowered to Minor | SI Sec. 2 (p. 12) states B18's regimes (SF 80–100 K, crossover 100–110 K), Table S3 (p. 19) prints the Tc and T_BKT of each sample and the abstract's "non-universal": the differences are disclosed, the qualitative sequence is shared, and rewording to "qualitatively similar" leaves every conclusion as written. The thin replication bears on C-05 and G-03, which stay Major. |
| G-01 (Major) | ℓφ(68 K) ≫ t near Tc, where the SF fits live; BKT behaviour is observed; 2D is standard for BSCCO. | yes, I-4 and D-09 (circular use of BKT; ℓφ ≈ t in the HLN window; Pearl-length and stiffness estimates, flagged as resting on a recalled λ) | none; the Pearl and stiffness arithmetic was recomputed (§2). Rating rests on the circularity and on D-09, not on the recalled λ alone | — |
| G-03 (headline, Major) | SF-type fits describe the MC at 68–100 K and the R(T) foot is BKT-like; vortex dynamics is the explanation of the resistive state below Tc. | yes, I-1 (no vortex-dynamics analysis; blocked by C-05) | none | — |
| G-04 (headline, Major) | The HLN window is 10 K wide, so QI is "subordinate" and "confined to a narrow precursor regime". | yes, I-2 and G-04 (the paper's own "dominate the low-field transport" at p. 6, and no joint fit) | none | — |

Contradicted verdicts re-examined with the same test (basis checkable in the paper):

| Claim | Strongest reply | Action |
|---|---|---|
| A-02, A-03 | typical recipe; typo | stand (Table S2 and S3 and the Fig. 1 caption read directly) |
| C-02 | the range is a loose bound that includes the B_c2 range | stands (Minor): "corresponding" is contradicted by Eq. 13; the review's strongest reading already says it includes the cited range |
| C-04 | "approximately" | stands (Minor, Medium): the factor 1.9 on τφ is beyond rounding |
| E-02 | "such cusp" means a WAL-sign cusp; SI p. 15 itself calls the control's feature "a dip in the MC" from "weak localization (WL), rather than weak antilocalization (WAL)" and Table S3 row 3 says "no WAL like cusp in MC" | verdict changed to Partially Supported (Minor, Medium): the statement holds in the narrower form |
| E-06 | small residual | stands: the residual in Fig. S6b is a smooth, mirror-symmetric oscillation of ±0.05 µS with a central dip, not scatter |
| F-04 | features are "in the vicinity" of each other | verdict changed to Unsupported (Minor, Medium): the offset (re-read 77.7 against 80.1 K) is at the 2.4 K data spacing of Fig. 3b |
| G-06 | the sentence concerns magnetoconductance in films | stands (Minor): the paper's own Table S1 (rows 4 and 9, magnetoresistance showing suppressed fluctuations) and ref. [34] (fluctuation conductivity of Bi-2212 whiskers) are electronic-transport studies; the review keeps the strongest reading that restricts the novelty to thin-film MC |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Source description of Weitzel et al. [24] (C-002): "no field-dependent measurement", "reports no crossover" | corrected as in §1; status corrected, error unsupported | `04_references/ref_24.md`, `03_scrutiny/group_G.md`, `06_synthesis.md` (§4, §6, Appendix B, A), `citations.json` | G-08 | confidence High → Medium; verdict (Partially Supported) and severity (Minor) unchanged |
| 2 | E-02 judged Contradicted although the SI separates the control's WL dip from a WAL cusp | verdict Partially Supported, confidence Medium | `03_scrutiny/group_E.md`, `06_synthesis.md` (§4, I-3, Appendix A), `claims.json` | E-02 | yes: Contradicted → Partially Supported |
| 3 | C-05 point (i) said a 5.9 G_N excess is "not the small correction that Gaussian AL/MT theory describes" without checking the plane count | softened; estimate added (§2) | `03_scrutiny/group_C.md`, `06_synthesis.md` (I-1) | C-05 | no (Partially Supported, Major) |
| 4 | F-04 judged Contradicted on an offset at the resolution of Fig. 3b | Unsupported; zero crossing re-read | `03_scrutiny/group_F.md`, `06_synthesis.md` (§4, Appendix A), `claims.json` | F-04 | yes: Contradicted → Unsupported |
| 5 | E-04 rated Major (defence pass, §5) | Minor | `03_scrutiny/group_E.md`, `06_synthesis.md` (§1 count "twelve" → "eleven"; issue I-4 removed from §3.2 and moved to §4; issue I-5 renumbered I-4; §8 cross-references; Appendix A), `claims.json` | E-04 | severity lowered, verdict unchanged |
| 6 | B18's α = 0.58 at 110 K not weighed | added to D-06 and I-2 | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-06, D-03 | no |
| 7 | Layered-anisotropy reply to the 2D criterion not answered | added to D-09 | `03_scrutiny/group_D.md` | D-09 | no |
| 8 | "mm-size Hall bar": the paper gives only the substrate (5 mm × 5 mm), not the bar size | replaced by "at most 5 mm (substrate size; bar dimensions not given)" | `03_scrutiny/group_G.md`, `06_synthesis.md` (I-4, former I-5), `05_methods.md`, `01_checklist_and_references.md` | G-01 | no |
| 9 | Non-verbatim quotations (§3) and the C-003 Pearl-length paraphrase | corrected | `06_synthesis.md`, `03_scrutiny/group_C.md`, `04_references/ref_41.md`, `01_checklist_and_references.md` | — | no |
| 10 | Group summaries of groups E and F | counts updated | `03_scrutiny/group_E.md`, `03_scrutiny/group_F.md` | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: the statement that [24] has no field-dependent data or no crossover is gone from `ref_24.md`, group G and the synthesis, and C-002 appears in the synthesis, the blocks and `citations.json` only in its corrected description.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Hikami, Larkin, Nagaoka 1980), record only; it underlies the HLN functional form in D-01 to D-06, whose sign and size were checked against C-004 instead. The paper's own references [1]–[4], [6]–[17], [19]–[23], [26]–[40], [42]–[51], [53]–[56] were not opened; G-06 rests on the paper's Table S1 and ref. [34] as printed, and the recalled values (λ_ab ≈ 0.2–0.3 µm, ℓφ(T) trend of dephasing, 2D criterion ℓφ > t) are marked as recollection in the review; no Critical severity and no Contradicted verdict rests on them.
