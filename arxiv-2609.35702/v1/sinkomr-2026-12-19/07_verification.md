# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files, the paper text and the method files, and had not seen the reasoning behind the review. The web sources were opened in this phase from arXiv (full-text PDFs), Crossref and OpenAlex; the journal versions were not opened. Publisher pages (APS, Optica) were refused by the proxy.

## 1. Sources

Collected from every phase file (01, 02, 03, 04, 05, 06): 16 sources, C-001 to C-016. The first draft's Appendix B listed C-001 to C-011; C-012 to C-016 were named in the phase files without an entry and were added. Record check (`verify_citations.py` on `citations.json`): 16 of 16 records match on first author, year and title; the only notice is the erratum on C-016.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Wolfowicz et al. 2020 (arXiv:1908.09817) | full_text | error | other (wording overstated the source) | The review said the source attributes widths of this size "mainly" to unresolved spin structure; the source says "likely broadened by the many unresolved electron and nuclear spin states ... in addition to the more typical inhomogeneous strain and spectral diffusion". Wording patched in E-05, 05_methods Topic 7, ref_15, ref_16, synthesis I-2 and §6. The argument survives through C-002, which attributes the width to the 16 hyperfine levels; E-03 and E-05 verdicts unchanged. Status corrected. |
| C-013 | Koller et al. 2025 (arXiv:2501.05896) | full_text | error | unsupported | The Phase 1 triage row listed it as a source of "spin relaxation times up to 28 s". It quotes "in excess of 20 s at 100 mK" from other works and reports no 28 s value. Triage row reworded; no claim rests on it. Status corrected. |
| C-009 | Brouri et al. 2000 | abstract (OpenAlex copy) | could not open beyond the abstract | n/a | The abstract does not address dead-time-corrected thresholds, so the benchmark role given in P-30 is not confirmed. No verdict rests on it (D-06 is recomputed from the paper's own derivation). Access corrected from metadata to abstract; status unverified. |
| C-014 | Dibos et al. 2018 | abstract (OpenAlex copy) | could not open beyond the abstract | n/a | Abstract does not mention stamping or N₂ tuning, for which the paper cites it. Triage row reworded so that it states only what the paper cites it for. Unverified; no claim rests on it. |
| C-015 | Dibos et al. 2022 | abstract (OpenAlex copy) | could not open beyond the abstract | n/a | The paper cites it for TiO₂ thin-film integration; the abstract fits that. Not used for any claim. Unverified. |
| C-016 | Mandelshtam and Taylor 1997 (SI ref. 4) | metadata | could not open beyond the record | n/a | Crossref lists an erratum (doi:10.1063/1.477013, 1998). Neither text opened. Unverified; no claim rests on it. |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012 (10 sources). Of these, C-007 and C-010 were read at abstract level (Crossref abstracts); the others in full text. C-011 was upgraded from abstract to full text in this phase. C-012 (the paper's ref. [40], van de Stolpe et al.) was missing from Appendix B; opened in full text: it concerns single V2 (V_Si) centres in commercially available bulk-grown 4H-SiC and says "In this material, diffusion is likely caused by charges associated with residual defects and shallow dopants", which is what E-04 uses it for.

What the opened sources say, checked against the review's statements: C-001 g⁽²⁾(0) = 0.1(1), lifetime 0.17 µs "identical to ensemble", 750 MHz at 0.1–0.15 T, PSB-only detection, bunching assigned to a shelving state; C-002 about 600 MHz, 16 hyperfine levels with an interaction of about 200 MHz, linewidth falling with applied field, g⁽²⁾(0) = 0.255 ± 0.180, no objective-transmission value; C-003 k site 163 ns, η_rad 23 %, η_tot 8.9 %, DW 0.39 (calculated radiative lifetime with measured total lifetime), and no "2 %"; C-005 15.7 and 5.3 ns, F about 48; C-004 "upper bound" convention; C-006 25 s at 100 mK; C-008 "57 ms to above 27 s" (the journal abstract says T₁ "can exceed 20 seconds"; the paper's "28 s" was found in no source opened).

## 2. Numbers

Recomputed with Python from the paper's values (inputs in the paper: Eq. 7, Table 3, p.3, p.7, SI Sec. 6 and 7).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03 / I-1: F_P range, SI Eq. 7 | 12–118 | 11.82 and 118.2 | F_P = (167/109 − 1)/(0.9 × 0.25 × η_QE) = 0.5321/(0.225 η_QE); η_QE = 0.2 → 11.82; 0.02 → 118.2 | yes |
| F-02: efficiency 0.21–0.23 ("at least 21 %") | 0.2165–0.2326 | 0.2162–0.2325 | η_CW × η_wf × F/(F+1) = 0.35 × 0.67 × F/(F+1) = 0.2345 × F/(F+1); F = 11.82 → 0.2162; F = 118.2 → 0.2325; F = 30 → 0.2269 (paper 0.227); F = 6.6 → 0.2036 | yes (the review's 0.2165 used F = 12) |
| F-04: Table 3 product vs 0.0108 | 0.0595; 5.5 times | 0.05946; 0.0398 with η_wf; ratio 5.51 | 0.88 × 0.8125 × 0.792 × 0.80 × 0.1875 × 0.7 = 0.05946; × 0.67 = 0.03984; 0.05946/0.0108 = 5.506; 0.0108/0.05946 = 0.182. No subset of the listed entries reproduces 0.0108 (all subsets of the 8 listed factors searched, ±3 %) | yes |
| G-03: 150 nm → 15 nm | about 6, not about 20 | 6.05 (75 nm); 5.95 (75.7 nm) | decay length 150/ln(980/135) = 75.67 nm; exp(135/75) = 6.05; 980·exp(−15/75.7)/135 = 5.95; 20-fold would need 135/ln 20 = 45.1 nm; interface cap 980/135 = 7.26, and 20 × 135 = 2700 > 980 | yes (the interface cap is an added check) |
| D-06: dead-time threshold | 0.346 (0.3465) | 0.34641 | S = exp(−40/109) = 0.69283; ½ S = 0.34641 | yes (0.3464, which rounds to the paper's 0.346) |
| D-02: distance from threshold | 40 σ, about 19 times | 39.95 σ; 18.8 | (0.346 − 0.0184)/0.0082 = 39.95; 0.346/0.0184 = 18.8 | yes |
| E-02: transform limit, SE1 | 1.46 MHz (paper 1.45) | 1.4601 MHz | 1/(2π × 109 ns) = 1.4601 MHz; the paper's 1.45 is a rounding difference of 0.7 % (within the ±1 ns on τ) | yes |
| E-02 / B-09: transform limit, Sample A | 1.32 MHz (paper 1.3) | 1.315 MHz | 1/(2π × 121 ns) | yes |
| E-03: ratio to the limit | 465 (2.7 orders) | 465.5; 2.668 orders; 462 with 1.46 | 675/1.45 = 465.5; log₁₀ = 2.668; 750/1.46 = 514 | yes |
| D-05: τ predicted by F_P = 30 | 147 to 71 ns | 147.1 and 71.1 ns | τ = 167/(1 + 0.9 × 0.25 × η_QE × 30); η_QE = 0.02 → 147.1; 0.2 → 71.1 | yes |
| F-02: with the values of [14] | F_P 6.6; efficiency 0.204 | 6.59; 0.2036 | (167/109 − 1)/(0.9 × 0.39 × 0.23) = 6.59; 0.2345 × 6.59/7.59 = 0.2036 | yes |
| A-02 (random) | Q 12 344; 19.0 GHz; η_CW 0.28 | 12 343.8; 18.99 GHz; 0.276 | 1278.82/0.1036; c·Δλ/λ² with 103.6 pm; ½(1 − √0.2) | yes |
| F-01 (random) | η_CW = 0.35 | 0.350 | ½(1 − √(1 − 0.91)) = ½(1 − 0.3) | yes |
| B-04 (random) | 120/3.1 = 38.7 (paper: ≃ 38) | 38.71 | 120/3.1 | yes (the paper truncates 38.7 to 38) |
| D-02 (random) | relative brightness r ≈ 0.013 | 0.0136 | 2r/(1 + r)² × 0.6928 = 0.0184 → t = 0.02656; r = 0.0136 | yes |
| E-06 (random) | 147 MHz; 182 ms | 146.6 MHz; 181.6 ms | c × 0.8 pm/(1.279 µm)²; 20.7/0.114 | yes |
| F-05 (random) | 3.85 %; 2.75 %; 1.87 %; ratio 11.8 | 3.846 %; 2.747 %; 1.868 %; 11.78 | sin²(θ_C/2) with θ_C = asin(1/2.6) = 22.62°; θ = asin(0.85/2.6) = 19.08°; × 0.68; 0.22/0.0187 | yes |
| C-05 (random) | 1.37 eV | 1.370 eV | 1239.84/905 | yes |

Values read off figures on which a Major finding rests were looked at again in the rendered pages: Fig. S8b is labelled "675 ± 40 MHz" and its caption states the data were taken "without the use of the 905 nm repump laser" (E-01, and the 675 MHz in E-05), and Fig. S7a shows spectra flat from 0.1 to 400 MHz with a single hole (used in the defence pass for E-03). The SI statements "the success rate ... is critically dependent upon the SiC surface roughness" and "up to 95 %" (SI p.5, I-3) were found in the text.

## 3. Quotations

`build_claims.py --paper` found all 48 claim texts exactly in the paper text (48 exact, 0 as words only, 0 not found). The quotations from the paper in the Major findings and their scrutiny blocks (D-05, E-03, E-05, G-01 and the synthesis) were checked mechanically against the paper text and both extractions; every one was found except fragments the quote-pairing pattern cut across sentences (not quotations). The review's quotations from sources ([15], [16], [14], [38], [22], [18], [17], [20], SI [9], [33]) were checked against the opened texts; all are verbatim, apart from superscripts lost in extraction. The recorded quotation in `citations.json` for each source opened was checked against its text (C-002 and C-013 need the unwrapped raw text because of the two-column layout). Not matched: none that belong to a Critical or Major finding.

## 4. Consistency

All 48 rows of Appendix A were compared with `claims.json` (tier, verdict, severity, confidence): no differences. The nine headline claims in the §9 table are the nine claims flagged headline in the registry and in `claims.json`. One change in this phase: G-04 confidence Medium to High, because the full text of the source was opened; it was made in the scrutiny block and in Appendix A, and `claims.json` was rebuilt from the blocks with `build_claims.py --write` (0 problems, 0 warnings). Verdict counts: 29 Supported, 14 Partially Supported, 3 Unsupported, 2 Contradicted; severities 15 Minor, 4 Major, no Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (I-1) | The ensemble on Sample A shows the same ZPL-only lifetime shortening tracking the cavity (Fig. S5); bulk implanted single V has a lifetime identical to the ensemble [15], so implantation does not shorten it; the cavity was tuned onto SE1 (Fig. 3a); three estimates of F_P (12–118, about 30, ≤ 38) agree and SE1 is shorter than the ensemble (SI p.16). | yes, in the D-05 block and I-1 (control exists only for the ensemble; alternatives not excluded; the estimates are not independent; the simulated F_P = 30 predicts 147 to 71 ns, which brackets 109 ns without discriminating) | none | SI p.16 ("Due to the agreement of these three estimates ...") does not supply the missing control: none of the three is a same-emitter detuned lifetime. Severity stays Major by the rubric's test: the abstract states the cause as shown; the narrower form (shorter lifetime, consistent with Purcell) stands. |
| E-03 (I-2) | The sentence says "indicating"; slow diffusion on the 0.2 s scale is measured directly (SI Fig. S11, 140 MHz shift recovering over 182 ms) and scans drift (the drift-free selection changes 750 to 675 MHz); the ensemble hole-burning spectra scan 0.1–400 MHz at zero field and show a single 50 MHz hole with no hyperfine side structure (Fig. 2f, Fig. S7a), so hyperfine broadening is not the cause. | partly: the review accepted that diffusion is present and that the 140 MHz shift is a fraction of 675 MHz; it did not address the hole-burning spectra | answered with evidence (block E-03 and I-2 extended); no change of verdict or severity | Fig. S7a (SI p.11) is flat within ±400 MHz for Sample A, which argues against a resolved comb in that window but is a different sample and range; the sources report a hyperfine interaction of about 200 MHz [C-002], and the standard splitting A(I+½) ≈ 800 MHz (recalled, not checked in a source) lies beyond 400 MHz; both benchmark works describe unresolved spin structure for single emitters. The paper (p.6) calls diffusion the dominant cause without excluding this; the conclusion (spectral diffusion is present, its share unknown) survives as the narrower form. Major kept: a substantial conclusion (the diagnosis of the width, on which E-04 and the outlook rest) must be weakened. |
| E-05 (I-2) | The claim is a literature comparison: 675 MHz against 750 MHz [15] and 600 MHz [16] shows no broadening beyond the sample-to-sample spread; the stamping leaves the SiC untouched after implantation (p.8, "non-destructive nature"). | yes, in the E-05 block (sensitivity of the comparison; different field, temperature and repump; no unstamped control; ±100 MHz scatter); provenance of 675 MHz (no-repump dataset) added in Phase 7 | none | p.8 states the comparison and conclusion; the narrower statement "no broadening beyond the ±100 MHz scatter of bulk values" stands, "does not measurably degrade" is not shown. Major kept (a substantial conclusion must be narrowed). |
| G-01 (I-3) | The sentence is about a platform, not a demonstrated spin-photon interface; the paper lists coherent spin control, sub-100 mK operation and diffusion suppression as the remaining milestones (p.8); fabrication uses commercial SOI and SiC wafers and standard Si processing, blocks of 70–80 cavities are transferred at once, and the SI reports yields up to 95 % (SI p.5). | yes, in the G-01 block and I-3 (yield only for non-implanted, smooth chips; no statistics on Sample B; e-beam in a user facility; wafer-scale route is bonding [33]; per-cavity N₂ tuning) | none | p.8 ("remaining milestones") states the spin limitation, which alone would be Minor; but the abstract's closing sentence still says the results "establish" a scalable platform, and the yield limitation sits only in SI p.5 ("critically dependent upon the SiC surface roughness"; 95 % for non-implanted samples), so the paper's conclusion goes on to ignore it (rubric: a stated limitation is Minor unless the conclusions ignore it). Narrower form (optical interface on commercial wafers) stands. Major kept. |

No verdict or severity was lowered or raised by the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "mainly" overstated what [15] says about the origin of the linewidth (C-001) | Reworded to what each source says: [16] 16 hyperfine levels; [15] unresolved spin states in addition to strain and spectral diffusion | 05_methods.md, 03_scrutiny/group_E.md, 04_references/ref_15.md, ref_16.md, 06_synthesis.md (I-2, §6) | E-03, E-05 | no |
| 2 | Source [40] (C-012) was relied on by E-04 but not listed in Appendix B | Added C-012 (opened in full text, confirmed); added to E-04 basis and to Appendix B and §6 | 03_scrutiny/group_E.md, 06_synthesis.md, citations.json | E-04 | no |
| 3 | Phase 1 triage row attributed "28 s" to Koller [21] and described the Dibos papers as the basis of methods without a source read | Rows reworded; C-013 corrected, C-014 and C-015 unverified; added to the citations table | 01_checklist_and_references.md, citations.json, 06_synthesis.md | none | no |
| 4 | G-06 put Astner [18], which the paper does not cite for the 28 s statement, beside [17] as the sources behind the value and implied that 28 s was confirmed | Block states that only [17] gives a value (above 27 s), [21] quotes "in excess of 20 s" from other works, Astner is corroboration, and 28 s was not found | 03_scrutiny/group_G.md | G-06 | no (Supported, Medium) |
| 5 | Brouri (C-009) recorded as metadata only and described as a benchmark for the dead-time threshold | Access set to abstract, status unverified, text states that the abstract does not address the threshold | 01_checklist_and_references.md, 05_methods.md, 06_synthesis.md, citations.json | none | no |
| 6 | Thomas et al. (C-011) read at abstract level | Full text opened; G-04 block, ref_20 and synthesis updated; G-04 confidence Medium to High | 03_scrutiny/group_G.md, 04_references/ref_20.md, 06_synthesis.md | G-04 | confidence only |
| 7 | G-03 check did not use the strongest form of the paper's own numbers | Added: even at the interface the gain over 150 nm is 980/135 = 7.3, so 20 × 135 = 2700 exceeds the maximum of 980 | 03_scrutiny/group_G.md, 06_synthesis.md | G-03 | no (Contradicted, Minor, High) |
| 8 | E-03 and I-2 did not answer the hole-burning reply (§5) | Answer added | 03_scrutiny/group_E.md, 06_synthesis.md | E-03 | no |
| 9 | Appendix B and C out of date | Rebuilt for C-001 to C-016, limits restated | 06_synthesis.md | none | no |

Minor discrepancies noted and not changed: E-02 recomputes to 1.460 MHz, the paper rounds to 1.45; B-04 recomputes to 38.7, the paper writes 38.

Final sweep: after corrections, a search of every phase file for the wording "mainly", "largely", "source not opened" and "abstract read" found no remaining use of a source statement marked as an error (the Brouri, Koller and C-001 wording is corrected everywhere).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 Brouri et al. 2000 (only checklist item P-30's benchmark; no verdict rests on it), C-014 and C-015 Dibos et al. (only the Phase 1 triage of the paper's methods citations), C-016 Mandelshtam and Taylor (only the notice reported in Phase 1). Sources read at abstract level only and confirmed: C-007 (C-05) and C-010 (A-01, G-01). The journal versions of the arXiv preprints were not opened; the paper's "28 s" (G-06) was not found in any source opened.
