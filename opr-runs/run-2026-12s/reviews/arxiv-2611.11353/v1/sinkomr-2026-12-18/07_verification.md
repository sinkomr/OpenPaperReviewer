# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the output folder and the paper, but not the reasoning that produced phases 1 to 6)
Web access: yes (Crossref and arXiv only; the reference texts in /root/opr-work/S0005/refs were reopened and searched in this run)

Order of work: `verify_citations.py` and `build_claims.py --write` were run first, before any reading (17 of 17 records match; 50 of 50 claim texts found verbatim in the paper text). The mechanical result is repeated at the end of this log.

## 1. Sources

All 17 citation entries were collected from the files (citation ids C-001 to C-017 appear in the blocks, the reference notes, the methods file and the synthesis; none is missing from the table, none is cited without an entry). No source is an error. The rows below are the sources that could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Ishikawa et al., Solid State Commun. 19, 525 (1976) = paper's [7] | metadata (Crossref) | could not open | — | stays unverified; G-04, G-06 and part of C-01 stay marked as resting on an unverified source (all three are Cannot Evaluate/Minor or Supported with Medium confidence, none is Critical or Contradicted) |
| C-007 | Matsunaga et al., J. Phys. Soc. Jpn. 51, 1153 (1982) = [27] | metadata | could not open | — | stays unverified; E-06 stays Cannot Evaluate |
| C-008 | Plumer and Walker, J. Phys. C 15, 7181 (1982) = [36] | metadata | could not open | — | stays unverified; the E-03 finding does not rest on it (it rests on the paper's own sentences) |
| C-009 | Dalmas de Réotier et al., Quantum Beam Sci. 2, 19 (2018) = [12] | metadata | could not open | — | stays unverified; D-09 rests on [11] (C-001) for its content |
| C-010 | Grigoriev et al., Phys. Rev. B 74, 214414 (2006) = [9] | metadata | could not open | — | stays unverified |
| C-011 to C-015 | Hamilton 1965; Bérar and Lelann 1991; McCusker et al. 1999; Pérez-Mato et al. 2012; Rietveld 1969 | metadata | could not open | — | stay unverified; they are benchmarks for checklist items and are marked "unverified judgement" |
| C-016 | Stishov et al., Phys. Rev. B 76, 052405 (2007) = [2] | metadata | could not open | — | stays unverified; E-07 rests on C-004 |
| C-017 | Ishida et al., J. Phys. Soc. Jpn. 54, 2975 (1985) = [8] | metadata | could not open | — | stays unverified; G-04 |

Records: authors, title, venue, year and DOI of all 17 entries were confirmed by Crossref (`verify_citations.py`: 17 matches). Three entries (C-002, C-003, C-016) are flagged by the script as "title not found in the reference text"; that is expected: the paper's reference list gives no titles, and C-002 and C-003 are the same record as C-001 (the same DOI), cited for other statements. By hand: the paper's list ([2], [7], [8], [9], [11], [12], [13], [27], [28], [36]) agrees with the entries on authors, journal, volume and year. Not rechecked here: the review's statement that 27 of the 39 reference records of the paper were checked (it is outside the citations table).

Valid and confirmed (opened in this run, quotation found in the source, and it supports the specific statement): C-001, C-002, C-003, C-004, C-005 (5 sources).

- C-001 (reference [11], phase shift; D-08, D-09, C-06): "We find the phase of the moments in orbit 1 to be shifted by about −2 degrees relative to the value given by the scalar product k · r." found in the Conclusions of arXiv:1605.00936; the −2.04(11)° and the 3×10⁻⁴ change of |F_mag|² ("very difficult to evidence in a neutron scattering measurement") are in Sec. V. Supports D-08 and D-09 as written.
- C-002 ([11], moment; D-03): the abstract sentence "a Mn magnetic moment consistent with the value extracted from magnetization measurements" is in the source; Table I gives m = 0.385(1) μB per Mn (k = 0.35 nm⁻¹, θ = 54.7°, ϕ = 45°, φ = −2.04(11)°). Eq. 1 of the source is a constant-magnitude helix (m cos(·) a − m sin(·) b with orthonormal a, b), so m is the moment magnitude and the comparison with the paper's 0.535 μB is like for like. The source's introduction also gives "m = 0.4 µB per Mn" below 29 K. The quotation does not contain the number 0.385, which is in a table cell; the note says so.
- C-003 ([11], coordinates; A-01, A-02, and the helix along ⟨111⟩ in C-01): "xMn = 0.138 and xSi = 0.845" found; the source also gives the opposite setting xMn = 1 − 0.138 = 0.862, which matches the paper's 0.86358.
- C-004 ([28]): "so small (∆V/V ≈ 10⁻⁶, ∆S/R ≈ 10⁻⁴)" found in the introduction of arXiv:1606.00154. It is a volume change at T_N. It supports E-07. It does not give the expected single-arm rhombohedral strain, so the review's use of it as a "scale" for E-03 was too strong; the wording was corrected (section 6) and the E-03 finding does not rest on it.
- C-005 ([13]): "cell parameters a, b, c = 4.7776(1), 4.7823(1), 4.7854(1) Å" found in Sec. III of arXiv:2209.15468; (c − a)/ā = 1.63×10⁻³ as the paper says.

Reference [11] is used for three different statements (C-001, C-002, C-003); each was checked on its own, and each is supported. One labelling slip was fixed (section 6).

## 2. Numbers

Recomputed from the paper's printed values with a hand-written incomplete-beta routine (check: F(1,10) upper tail at 4.9646 gives 0.0500; F(5,20) at 2.7109 gives 0.0500). Script: /root/opr-work/S0005/phase7/calc.py, mag.py.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-2: ΔS, H1 | 41.2 | 41.23 | 1810.00 − 1768.77 (Table S5) | yes |
| D-01: F test H1 | F = 2.30, p = 2×10⁻³ | F = 2.299, p = 1.9×10⁻³ | F = (ΔS/17)/(S_free/(N − 22)), N = 1699: (41.23/17)/(1768.77/1677) | yes |
| D-01: ΔS, F, p, H2 | 74.0; 3.95; 1×10⁻⁷ | 73.96; 3.949; 9.9×10⁻⁸ | 1921.48 − 1847.52; same formula | yes |
| D-01: H3 (20–96°) | 81.8; 4.69; 8×10⁻¹⁰ | 81.82; 4.692; 8.3×10⁻¹⁰ | 1617.44 − 1535.62; N = 1519 | yes |
| D-01: H4 | 60.3; 3.18; 1×10⁻⁵ | 60.34; 3.175; 1.25×10⁻⁵ | 1935.06 − 1874.72; N = 1699 | yes |
| D-01: ΔS/S and χ² ratios | 1–4 % | 2.3, 3.8, 5.1 (H3 20–96°), 3.1 % of S_ideal; χ² ratios 1.3, 3.0, 4.1 % | Table II / S5. The χ² columns reproduce S/(N − npar): 1810.00/1694 = 1.0685; 1768.77/1677 = 1.0547 | yes (the residual-sum gap for H3 is 5.1 %, a little above the "1–4 %" of the χ² columns; the block states both) |
| D-01 (not in review): H3 on the full grid | not given | ΔS = 73.4, F = 3.18, p = 1.2×10⁻⁵; χ² ideal 1.3887 | Table S5 row "H3", Fig. 3 caption | added here: same conclusion; Fig. 3 itself uses the full-grid fits |
| D-03: M = √(3/2) m1k | 0.5353(33) | 0.5354(33) | 1.22474 × 0.43713 = 0.53539; σ 1.22474 × 0.00269 | yes |
| D-05: inverse-variance mean | 0.4371(27) | 0.43713(269) | weights 1/σ² of 0.4410(56), 0.4426(59), 0.4335(36) | yes |
| D-05: Table II amplitudes | 0.4391(25) | 0.4391(25) | same, 0.4410(56), 0.4426(57), 0.4372(33) | yes |
| D-03: DMC offset | 8 %, 5.8σ | 8.2 %, 5.76σ | (0.4729 − 0.43713)/√(0.0056² + 0.00269²) = 0.0358/0.00621 | yes |
| D-03: difference from 0.385 and 0.4 | 39 % and 34 % | 39.1 % and 33.8 % | 0.5354/0.385 − 1; 0.5354/0.4 − 1 | yes |
| D-04: 4 m4k = 2 m1k | 0.874(5) | 0.8743(54); √6 × 0.2186 = 0.5355 | 2 × 0.43713; the maximum 4 m4k follows from Eq. S14 (h Σ√(1 − c_j²) ≤ 4h√(2/3), h = √(3/2) m4k gives 4 m4k; Σ c_j² = 4/3) | yes |
| D-03: magnetic-to-nuclear ratios "reproduces Table S6 to about 10 %; 0.385 would give about half" | 1.4, 1.1, 1.9, 8.7 % | 1.42, 1.10, 1.87, 8.55 % at 0.535 μB; 0.73, 0.57, 0.97, 4.43 % at 0.385 μB | own single-arm helix model: p = 2.695 fm/μB, b_Mn = −3.73 fm, b_Si = 4.149 fm, x_Mn = 0.86358, x_Si = 0.15454, B_Mn = 0.103, B_Si = 0.094 Å² (paper), Mn²⁺ form factor (0.772, 0.683, 0.542, 0.485), I_mag ∝ (M/2)²f²(1 + (q̂·k̂)²)|F_Mn(G)|² over the cubic family and both satellites, divided by Σ|F_N|² | yes, with the caveat that the scattering lengths and the form factor are not printed in the paper; the paper's printed numbers (x, B, Table S6) allow this only with those outside constants. {110} comes out 8 % below the printed 1.54–1.62 %, in line with the review's "about 10 %" and with the unknown form factor |
| E-03: 6.9×10⁻⁵ (6.8×10⁻⁵ recomputed) | ε_sens | 6.83×10⁻⁵ | (π/180)√(σ_U/(32 ln 2)), σ_U = 3.4×10⁻⁴ deg² (Eq. S3) | yes |
| E-03: excursion of a(T) 7.5×10⁻⁵ | 7.5×10⁻⁵ | 7.47×10⁻⁵ | 3.4×10⁻⁴ Å/4.5511 Å, read from Fig. 2 (see below) | yes |
| Other 1 (random, E-04) | σ_a/a = 5.5×10⁻⁶; HI−HR 3.6×10⁻⁴, 24× the HI error | 5.49×10⁻⁶; 3.64×10⁻⁴; 23.6× | 0.000025/4.552745; (4.552745 − 4.55109)/4.55109; ÷ (0.00007/4.55109) (Table S3, Sec. III) | yes |
| Other 2 (random, B-07) | k differ by 3.2σ, χ² = 10.1 for 2 dof | 3.15σ (H1 vs H2); χ² = 10.10 about the weighted mean 0.014701 | (0.01520 − 0.01433)/√(0.00019² + 0.00020²); Σ((k − k̄)/σ)² for 0.01433(19), 0.01520(20), 0.01467(12) | yes |
| Other 3 (random, E-01) | U(1.8 K) − U(55 K) = 0.00019(49) | 0.00019(49) | −0.00382 − (−0.00401); √(0.00035² + 0.00034²) = 0.00049 | yes |
| Other 4 (random, B-04) | sum 46.9 ± 28.3 (1.66σ); I100/I110 = 0.0064(39); 95 % limit ≈ 0.013 | 46.9 (12.7 + 34.2); 1.657σ; 0.0064/0.0039 = 1.64σ; 0.0064 + 1.645 × 0.0039 = 0.0128 | Fig. S2. The sum's error 28.3 exceeds the uncorrelated 26.9, so the two areas are positively correlated (ρ ≈ 0.10): consistent | yes |
| Other 5 (random, E-08) | 1.6×10⁻³ | 1.63×10⁻³ | (4.7854 − 4.7776)/mean(4.7776, 4.7823, 4.7854) | yes |
| D-06 | ΔS ≈ 15.6 for six extra parameters, p ≈ 0.016 | ΔS 15.6 gives F = 2.22, p = 0.039; with one varied parameter for the ideal fit and seven for the general fit, ΔS = 22.6, F = 3.23, p = 0.0037 | S = χ²(N − npar), χ² = 1.1785 and 1.1693, N = 1699 (S7); the paper does not state the parameter counts | no: p ≈ 0.016 is not reproduced under either reading. Corrected in the block to "between about 0.004 and 0.04". D-06 is Minor and the verdict does not change |
| D-06 / C-06: I100/I110 ≈ 3.1 % for the Table S8 solution | 3.1 %, more than 6σ above 0.64(39) % | not reproduced | Eq. S12 gives F_x, F_y, F_z at (100) in terms of Z_j. Reading Eq. S12 as the text extraction gives it, the null space S13 does not make the perpendicular component vanish (|F⊥|² of 0.35 and 4.35 for the two groups with the ideal Z_j), so the verifier could not set up the calculation (the extraction loses superscripts and conventions). The paper's own statement that the general fit "predicts nonzero intensities for both {100} groups" (S7) stands; the 3 % size is the review's estimate and is marked as not reproduced | not checked (Minor finding only) |
| Review: symmetry closure, covariance, null space of S13, topological charges | "reproduced" | not redone | outside this phase's scope (no Critical or Major finding rests on them; I-1 to I-3 do not) | not checked; the synthesis now says so in Appendix C |

Random choice of the "other" items: `random.sample` with seed 20261218 over {E-04, B-07, E-01, B-04, E-08, E-02, B-01, B-05, C-08, G-02} drew B-01, E-04, E-08, E-01 and C-08. E-04, E-08 and E-01 are the rows "Other 1, 3, 5" above (the rows "Other 2 (B-07)" and "Other 4 (B-04)" were computed in addition, because B-07 and B-04 feed D-01 and the {100} test). The other two drawn items:

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 (drawn) | 1.6 %, 1.1–1.4 %, 1.9–2.1 % (and {211} 7.5–8.5 %) | {110} 1.54–1.62 (mean 1.59); {111} 1.14–1.39; {210} 1.86–2.05; {211} 7.50–8.48 | Table S6, H1–H3 | yes (rounding) |
| C-08 (drawn) | four equal arms of m4k = m1k/2 give the single-arm intensity; rms moment equal | 4 (m1k/2)² = m1k²; ⟨\|M\|²⟩ = 6 m4k² = 1.5 m1k² = M1k²; √6 × 0.2186 = 0.5355 against M = 0.5354 | S6B, Eq. S14 | yes |

Figure readings checked again (300 dpi crops of pp. 4, 6 and 11):

- Fig. 3b (H3, {110}): free curve peaks at about 0.85, 0.95, 0.85; ideal curve about 0.74, 0.85, 0.74: an ideal-to-free deficit of 11–13 % (review: 12–15 %). Agrees within the reading error (±0.03). Note that Fig. 3 shows the full-grid H3 fits (χ² 1.3590 and 1.3887, per its caption), not the 20–96° fits of Table II; the F test above covers both.
- Fig. 5a (average of H1–H3, {110}): the 0.10° bins at 46.3–46.8° lie at −0.03 to −0.10, the lowest at 46.8°, where both curves are zero; at the first hump the free curve peaks at about 0.87 and the ideal at about 0.75 (14 %). Agrees with the review (0.05–0.11 below zero, 12–15 %).
- Fig. 2 (E-03 uses the scale): maximum 4.55117 Å near 10 K, minimum 4.55083 Å near 36 K, so the excursion is 3.4×10⁻⁴ Å = 7.5×10⁻⁵; plateau near 4.55105 Å between 17.5 and 24 K; steep fall between 25 and 29 K. Agrees.

## 3. Quotations

`build_claims.py` matched all 50 claim texts exactly against paper_raw.txt (50 exact, 0 as words only, 0 not found). By hand, the quotations used in the four Major blocks and in D-06 were searched in the whitespace-normalised paper text: S6B "conditional statistical errors, excluding nuclear-scale, profile-calibration and subtraction uncertainties"; Sec. III "Distinguishing it conclusively from a single-arm state requires comparing …"; "is generally expected to induce a rhombohedral distortion"; S3A "is not a confidence bound on rhombohedral strain …"; Sec. VII "is not a direct detection limit for rhombohedral strain" and "does not provide a quantitative prediction"; Sec. VIII "a structural argument in favour of the cubic 3 + 4D description among models giving comparable diffraction fits"; Sec. IV D "They therefore suggest possible departures from the ideal amplitude relations"; S7 "predicts nonzero intensities for both {100} groups" and "reproducible convergence does not establish a unique nonideal magnetic structure"; Fig. 2 text "Small variations of instrumental wavelength can also affect changes of this size …". All found. Two differ only in form: "the quoted moment …" (the paper has "The quoted moment …", capital T) and "isotropic domain-averaged tensor" (the PDF text has "domainaveraged", a lost line-break hyphen). No quotation was mislocated in a way that changes a finding; two locations in my own notes were corrected (the "imperfect cancellation" sentence is in Sec. IV, p. 5, and "as the reference description" is on p. 12). Quotations from the sources were checked in section 1.

Not matched by the mechanical step: none.

## 4. Consistency

Appendix A of 06_synthesis.md was compared line by line with `claims.json` (verdict, severity, confidence, tier) for all 50 claims by a script: no differences. The blocks and `claims.json` agree because `claims.json` was built from them (`build_claims.py --write`: 0 problems, 0 warnings). Counts: 36 Supported, 11 Partially Supported, 3 Cannot Evaluate; severities 4 Major, 9 Minor, 1 Cosmetic. Section 9 of the synthesis (headline table) agrees with the blocks. The only inconsistencies found were in labels: group_C.md cited [11] as "C-003" in C-01 (that id is the coordinates statement; the statement is a helix along ⟨111⟩, now listed under C-003's `used_for` as well, and the text now says C-001), and group_G.md cited [8] under C-006 ([8] is C-017).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major, headline) | "We say the ideal-helix χ² values *approach* the free ones (Sec. IV C); the ideal model *describes the principal features*; subtraction residuals are of the order of the magnetic signal (Sec. IV, p. 5; S2); the ideal helix is only our *reference description* and small deviations are not excluded (Sec. IV D); the S values are printed in Table S5. A significantly lower S for 17 more parameters is what one expects when the free fit absorbs subtraction residuals." | yes: the review separates the extinction half (sound) from the intensity half, uses the 'approach' wording of D-02 (Supported), lists subtraction residuals among the alternatives, and gives the narrower statement that stands | none: severity kept Major, verdict kept Partially Supported. Re-rated on the rubric: the stated caveats would cap it at Minor, but the abstract ("support") and Sec. VIII p. 16 ("very well described") go on past them, and a headline claim that stands only in a narrower form is Major. A test of a lower rating, Minor, failed because the review's narrower statement (leading-order agreement) is not the wording of the abstract. This is the lower end of Major | Sec. IV C, pp. 9–10 ("describes the principal magnetic features", "approach"); Sec. IV D, p. 12 ("as the reference description"); Sec. VIII, p. 16; Table S5; Figs. 3b and 5a (readings above) |
| D-03 (Major, headline) | "S6B says the errors are conditional and statistical; the value follows from standard scattering lengths and our fits (it can be reproduced); the 0.4 μB on p. 1 is a historical value that Ishikawa et al. took from magnetization, not a claim of ours; muon results depend on the muon site and hyperfine coupling, so 0.385 μB is not a neutron moment." | yes: the review cites S6B, reproduces the value (and the verifier did, within 8 %), and says the 34–39 % difference may be real | none: Major kept. The verifier's own reproduction shows the value is no slip. What remains is an uncertainty that the abstract and Sec. IV C give without its S6B qualifier, and an unreconciled 34–39 % difference from two values for the same material, one of them in the paper's own p. 1; narrowing the abstract number (adding the systematic uncertainty and a comparison) changes a headline quantity | S6B, p. 14 (caveat present only in the supplement); Sec. I, p. 1 and [11] Table I (0.385(1) μB); Sec. IV C, p. 9 |
| D-04 (Major, headline, blocked by D-03) | "The relations are exact and stated for the illustrated phase choice; 0.874 is an upper bound (S14)." | yes: the review says the relations are exact and that the number inherits D-03 | none: Major kept, because the headline number carries the same unquantified systematic as D-03 (severity follows D-03 and is not independent of it) | Eq. S14; S6B, p. 14 |
| E-03 (Major, headline) | "The abstract only claims *motivation*; Sec. III says that distinguishing the models *requires* comparing the predicted distortion with a quantitative detection limit; S3A says ε_sens is *not a confidence bound*; Sec. VII says equal-population domains give the same isotropic average." | yes: the review quotes the same passages and accepts "motivation" as a hypothesis | none: severity kept Major. The caveats are in the paper, but Sec. VIII, p. 17 ("provides a structural argument in favour of the cubic 3 + 4D description") goes on past them, so the limitation is not capped at Minor. This is the weakest of the four Major claims: if that sentence were reworded the abstract claim would stand as written | Sec. III, p. 3; S3A; Sec. VII, p. 16; Sec. VIII, p. 17 |

Opinion of the verifier, as asked:

- D-01 and E-03 are the ones most likely to be seen as overstated: both are "wording goes further than the evidence" findings in which the paper has already stated the limitation elsewhere. They are Major here only because of the rubric's headline rule and because the conclusion section goes past the caveats; a reader who weighs the abstract alone would call both Minor.
- I-1 (D-03, D-04) is the finding that matters most for a reader: it is the only one in which an outside source (opened) disagrees with a number in the abstract. It is not an error finding; the review is right to say that the 0.535 μB value is reproducible from the paper's data.
- In I-3 the review's use of [28] (volume anomaly 10⁻⁶) as a scale for a rhombohedral strain was too strong; the paper's own sentences are what carry E-03, so the finding survives, with wording corrected.
- Something the review did not stress: the H3 ideal fit on the full 11–96° grid has χ² = 1.3887 (Table S5, Fig. 3), against 1.0683 on 20–96°; the restriction is disclosed and explained in S5 (low-angle background), so this is not a finding, but a reader looking at Fig. 3 sees the worse fit. Also, k from H1 and H2 differ by 3.2σ (B-07) and the DMC amplitude is 5.8σ above the HRPT mean (D-03): both are in the review.
- The review's own calculations that were not redone here (symmetry closure, covariance, topological charges, and the {100} estimate of Table S8) carry the Supported verdicts of C-03, C-06, G-01 at High confidence. They are plausible and consistent with the paper's text, but a reader should not take "reproduced" as meaning that the verifier reproduced them.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [28] (volume change ≈ 10⁻⁶ at T_N) was described as setting the size of magnetoelastic strains "well below the 6.9×10⁻⁵ illustration"; a volume anomaly is not a rhombohedral shear strain | Reworded: indicates only an order of magnitude; the finding rests on the paper's own sentences. ref_28 note and C-004 note updated | 03_scrutiny/group_E.md, 04_references/ref_28.md, 04_references/ref_11.md (note on D-03), 06_synthesis.md (I-3), citations.json | E-03 (wording), E-07 (none) | no |
| 2 | D-06: "p ≈ 0.016" was not reproducible | Replaced by "about 0.004 to 0.04, depending on parameter counts the paper does not give"; the {100} estimate of 3.1 % marked as not reproduced by the verifier | 03_scrutiny/group_D.md, 06_synthesis.md (section 4 bullet, Appendix C) | D-06 (Minor) | no |
| 3 | Citation labels: [11] cited as C-003 in C-01; [8] cited as C-006 in G-04 | Corrected to C-001 and to C-006 and C-017; C-003 `used_for` now includes C-01 | 03_scrutiny/group_C.md, group_G.md, citations.json | C-01, G-04 | no |
| 4 | Notes in citations.json did not say that the sources were opened and checked in Phase 7 | Notes updated (C-001 to C-005 confirmed; C-006 to C-017 record re-checked, full text not opened, unverified) | citations.json | — | no |
| 5 | Appendix C said all calculations were reproduced; the verifier could not repeat some | Added a limits bullet listing what Phase 7 did and did not redo | 06_synthesis.md | — | no |
| 6 | I-1 text | Added the independent reproduction of the magnetic-to-nuclear ratios | 06_synthesis.md, group_D.md (D-03 note) | D-03 | no |

No verdict, severity or confidence changed in this phase. (A first draft of this phase lowered D-01 and E-03 to Minor; `build_claims.py` refused it under the rubric's rule that a headline claim judged Partially Supported is Major, and the defence reasoning above explains why the Major rating stands.)

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error), and no remaining statement that [28] sets the strain scale.

## 7. Outcome

Citation verification: partial.

Sources still unverified (record confirmed, full text not opened) and the statements that rest on them: C-006 ([7], Ishikawa 1976: G-04 priority claim, G-06 SANS map, the small-angle premise of C-01; all Cannot Evaluate, Minor, or Medium confidence), C-007 ([27]: E-06, Cannot Evaluate), C-008 ([36]: the paper's expectation of a rhombohedral distortion in E-03, which is not used as a basis), C-009 ([12]: the second half of D-09), C-010 ([9]: C-01 small-angle premise), C-011 to C-015 (benchmark sources of ad hoc checklist items P-24 to P-28, "unverified judgement"), C-016 ([2]: half of E-07), C-017 ([8]: G-04). No Critical finding and no Contradicted verdict exists, so none rests on an unverified source; the four Major findings rest on the paper itself and on C-002 and C-004 (both confirmed).

Validator (`validate_review.py`): one error remains, "run.json: no model is recorded for phase(s) 7", which only the person running the review can complete; no other error or warning.
