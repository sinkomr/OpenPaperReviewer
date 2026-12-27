# Verification log

Done in a fresh context: no. The whole review was run by one agent, because no sub-agent tool was available in this run. The checks below were made by re-reading the saved phase files and re-opening the sources and the paper text, not from memory.
Web access: yes

**Interruption.** The run was interrupted once by a usage limit. On resumption, the coordinator's message (recorded verbatim in prompt.md, "Later instructions") asked for the brief and saved files to be re-read. Both were re-read, and every saved file was intact. The review continued from where it had stopped, under the same isolation rules. The run was also continued once across a context compaction. After that, the planned verdicts and digitized numbers were taken from my saved notes, and each verdict was re-derived while its claim block was written. Where the re-check changed a planned verdict, the scrutiny file records the final one (see §6, item 4).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Chen et al., Sci. Bull. 68, 674 (2023) (ref. 29) | metadata | could not open | none | Kept as unverified. C-08 (Minor) also rests on C-008 and Fig. 6. The synthesis marks the ref. 29 statements as unverified (§3.2, §4). |
| C-012 | Anders, Thin Solid Films 518, 4087 (2010) (ref. 23) | metadata | could not open | none | Kept as unverified. B-08 is judged on the paper's own figures, with Low confidence. The corrigendum is noted in §4. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-013, C-014 (12 sources).

How they were checked:
- `verify_citations.py` was run on citations.json: 14/14 records match. For C-004 and C-014 the script reports "title not found" because of the "Hc2." formatting. I compared these by hand, and the titles agree with the Crossref record.
- Quotations from the full-text sources (C-001, C-002, C-003, C-005, C-006) were re-located in the downloaded texts in this phase. They are verbatim, apart from line breaks and hyphenation.
- The C-001 phrase "slightly too small to meet the Mott criterion" refers to its sample No. 3, which has T_M = 1250 K (Table I of the source). That matches how C-04 uses it.
- C-002 contains both the Anderson-theorem passage and "the VRH picture does not work anymore", quoted in C-04 and E-02. It also has a section "Suppression of the superconducting critical temperature" for granular metals, which E-02 and E-04 point to without quoting.
- C-003 states "BP = 1.84 × Tc".

No source was found to be in error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, synthesis §3.1 | R_hop/ξ = 0.12 (5 K), 0.07 (50 K), Fig. 5 film | 0.121, 0.068 | 0.375 × (0.054/5)^0.25 = 0.375 × 0.322; 0.375 × (0.054/50)^0.25 = 0.375 × 0.181 | yes |
| C-04 | max R_hop/ξ 0.23 | 0.228 | 0.375 × (0.68/5)^0.25 = 0.375 × 0.607 | yes |
| C-04 | min R_hop/ξ ≈ 0.01 | 0.012 | 0.375 × (5.6e-5/50)^0.25 = 0.375 × 0.0325 | yes |
| C-04 | T0/T > 51; T0 > 250–2500 K | 50.6; 253–2528 K | (8/3)^4 = 50.57; × 5 K, × 50 K | yes |
| C-04, E-07, synthesis | "about 2.5–7.5 orders of magnitude" | 2.6–7.7 | log10(253/0.68) = 2.57; log10(2528/5.6e-5) = 7.65 | yes (corrected, see §6) |
| C-04 | hopping energy < 0.15 kT | 0.152 kT | (1/4)(T0/T)^(1/4) at max 0.607 | yes ("below about 0.15") |
| C-04 | Fig. 5 change 15–50 K ≈ 6 % | 6.6 % | slope 0.492 × (15^-0.25 − 48.9^-0.25 = 0.130) = 0.064 in ln R | yes |
| C-04 | lowest-T0 films change ≈ 1 % over 15–50 K | 1.1 % | slope = T0^0.25 = 0.0865; × 0.130 | yes (corrected, see §6) |
| C-09, C-10 | T0 span ≈ 4.1 decades | 4.08 | log10(0.68/5.6e-5) | yes |
| A-06, E-06, Topic 4 | ρ ≈ 1.06–26 mΩ cm; 90–2200× epitaxial | 1.056–26.0; 88–2170 | R□ × 200 nm: 52.8 × 2e-5 cm; 1300 × 2e-5 cm; ÷ 12.0 µΩ cm | yes |
| D-04 | orbital WHH H(0) = 10.9 T | 10.87 T | 0.693 × 3.149 K × 4.98 T/K | yes |
| D-04 | orbital WHH at 2.0 K ≈ 5.3 T | 5.34 T | digamma equation (Eq. 2) solved at t = 0.635, scaled to H(0) = 10.87 T | yes (corrected, see §6) |
| D-04, D-06 | Pauli limit ≈ 5.7–5.8 T | 5.65–5.80 T | 1.84 × 3.07; 1.84 × 3.15 | yes |
| D-04 | Maki α ≈ 2.6–2.7 | 2.66–2.73 | √2 × 10.9 / 5.80; √2 × 10.9 / 5.65 | yes |
| D-08 | ξ = 7.17, 5.49, 5.03 nm | 7.17, 5.49, 5.03 | √(2.0678e-15 / (2π × H)) for H = 6.4, 10.9, 13.0 T | yes |
| E-03 | ratio 3.0–4.8 (7 nm), up to 6.8 | 2.97–4.84; 6.77 | 20.8/7, 33.85/7; 33.85/5.0 | yes |
| E-01 | T0 span in Fig. 8 ≈ 1.9 decades | 1.87 | log10(0.125/1.7e-3) | yes (corrected from 1.8, see §6) |
| B-07, synthesis | width ratio 1.6 vs R□ ratio 24 | 1.63; 24.6 | 33.85/20.8; 1300/52.8 | yes |
| D-05 | n = 3.48, H(0) = 6.37 T | refit of digitized points | least squares to Eq. 3 | yes, by construction (digitization) |

## 3. Quotations

- **Claim texts.** All 50 claim texts in claims.json were compared with paper.txt by a normalized string match (whitespace, hyphenation and punctuation folded). 48 match directly. B-05 and C-03 are verbatim, but each is split in the text layer by an interleaved figure caption. I confirmed the continuations at paper.txt lines 170 and 330. C-04's text joins two verbatim passages with an ellipsis.
- **Paper quotations in the synthesis and scrutiny files.** The quotations in §2–§3 of the synthesis were checked against the text: "WHH model performs better (R2 = 0.983), consistent with dirty-limit orbital pair breaking", "constrained only by data above 1.8 K", "ZrN15 data was smoothed", and "∼10⁻⁵ to ∼10⁻¹ K".
- **Typos in the paper.** "observe" and "l1 ocalization" are the paper's own and are quoted as they stand.
- **Mislocations.** None found.

## 4. Consistency

- Verdict, severity and confidence for each claim were taken from the scrutiny blocks by a script, which generated claims.json and Appendix A of the synthesis. The two agree by construction.
- I compared the synthesis §9 headline table with the verdicts by hand:
  - established = Supported;
  - established in part = Partially Supported;
  - not established = Unsupported;
  - contradicted = Contradicted.
- All 15 agree.
- Each group summary's verdict counts match its blocks:
  - A: 2 / 1 / 1 / 2 / 0
  - B: 2 / 4 / 4 / 0 / 0
  - C: 3 / 3 / 5 / 2 / 0
  - D: 4 / 4 / 1 / 1 / 0
  - E: 1 / 1 / 5 / 0 / 0
  - F: 0 / 4 / 0 / 0 / 0
- Total: 12 Supported, 17 Partially Supported, 16 Unsupported, 5 Contradicted, 0 Cannot Evaluate.
- No claim with a blocked_by entry is Supported. Every Contradicted verdict and every Critical severity has a paper location or a confirmed citation in its basis (C-04: Figs. 5, 7, C-001, C-002; E-02: Figs. 1, 7, 8, C-001, C-002; E-04: Figs. 3d, 8, Sec. III p. 5, C-002; E-07: Figs. 1, 7, C-001, C-002). None rests on C-009 or C-012.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-04 (Critical) | "T0 is a fitting parameter whose absolute value is sensitive to prefactors; the linearity in T−1/4 over a decade in T is the evidence." | Yes, in C-04. The Mott criterion depends on T0/T itself, not on prefactors. ln T is equally linear (R² 0.9986 vs 0.9984), so linearity does not discriminate. | none |
| C-04 | "Fig. 5's film may have a larger T0 than the Fig. 7 values." | Yes. The Fig. 5 slope gives T0 = 0.054 K, and the largest Fig. 7 value (0.68 K) still gives R_hop/ξ ≤ 0.23. | none |
| C-04 | "Granular or 2D VRH would change the criterion." | In part. The paper claims 3D Mott, which is what was judged. Any VRH variant still needs a hopping length well beyond the localization length or the grain size [C-002]. T0 below 1 K at T ≥ 5 K cannot give that. | none |
| E-02 (Critical) | "We only claim Tc is insensitive to T0 within our dataset." | Yes. That narrower reading is what E-01 credits (Partially Supported). E-02 claims more: a decoupling from *localization*, which needs C-04. | none |
| E-07 (Critical) | "R□ is an accepted disorder proxy, so a T0–R□ scaling shows disorder controls the upturn." | Yes, in E-07 and A-06. T0 and R□ come from the same curves, and the mechanism named, localization, is what fails. "Disorder correlates with the upturn" is credited (C-09). | none |
| D-02 (Major, Contradicted) | "Panel (a) is normalized to R4.5K, so its 50 % level is not the midpoint we used, which was referred to the normal state just above Tc." | In part. The curves are nearly flat between Tc and 4.5 K, so the two normalizations differ by a few per cent of R, not enough for a 0.15–0.35 K shift. Confidence is Medium because of digitization. | none; confidence already Medium |
| D-04 (Major) | "Our abstract means that orbital WHH fails; that is what we fitted." | Yes. The verdict credits exactly that (Partially Supported). The abstract names "the dirty type-II WHH model" without qualification, and the cited WHH III includes the spin terms. | none |
| D-06, D-08 (Major) | "We disclose the model dependence in the text and caption." | Yes, credited in D-06 and synthesis §2. The Major severity is for the abstract and conclusion quoting single values with no range, from one unidentified film. | none |
| E-01 (Major) | "Fig. 8 is meant to cover only superconducting films." | Yes. The selection is accepted, and the verdict is Partially Supported. The problem is that the conclusion is generalized beyond that set, while Fig. 1 shows the trend that the excluded films would carry. | none |
| E-04 (Critical) | "It is offered as an explanation, not as a demonstrated result." | Yes. The verdict is Unsupported, not Contradicted. But the abstract and conclusion state it as the explanation, so as a headline claim it does not stand. | none |
| E-06, A-06 (Major) | "Our films are all rock-salt ZrN by XRD, so composition differences are small." | In part. XRD with no peak positions or widths given cannot bound N/Zr or oxygen. The one film whose (111) peak shifts (B-03) is the most resistive. Resistivities 90–2200× epitaxial ZrN [C-013] imply a large change of some kind. | none |
| F-01, F-03 (Major) | "'Insulating' means dR/dT < 0 in common usage." | Yes, in F-01. With that reading the narrower form stands, which is why the verdict is Partially Supported. The Major severity is for "controlled" and for "localization" in F-03. | none |
| B-01 (Major) | "'No measurable change' refers to the phase, not to peak details." | Yes. That is the narrower form credited in B-01. | none |
| C-01 (Major) | "Within a fixed power the trend holds." | Yes. That is the narrower form credited. | none |

No verdict was lowered in the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Draft D-04 said orbital WHH reaches about 6.5 T at 2 K. Recomputed from Eq. 2, it is 5.34 T, close to the data at about 5.0 T. | The text now says the models differ by a few tenths of a tesla over the measured range and diverge only in extrapolation. | 03_scrutiny/group_D.md | D-04 | no |
| 2 | "3 to 7 orders of magnitude" for T0 against the Mott requirement; recomputed 2.6–7.7. | Changed to "about 2.5–7.5". | group_C.md, group_E.md, 06_synthesis.md | C-04, E-07 | no |
| 3 | "lowest-T0 films would change by less than 1 %"; recomputed 1.1 %. Fig. 8 T0 span "1.8 decades"; recomputed 1.87. | Changed to "about 1 %" and "about 1.9 decades". | group_C.md, group_E.md | C-04, E-01 | no |
| 4 | Planned (pre-writing) verdict for D-03 was Contradicted. On writing the block, the ranking "parabolic is poorest" holds for both the plotted form and the true Eq. 1. Only the label and the inference are wrong. | Judged Partially Supported, Minor. This was decided on the merits while writing the block. No recorded verdict was changed. | group_D.md | D-03 | no (first recorded verdict) |
| 5 | Same kind of change for F-02: planned Major. Since F-01 carries the headline consequence, the claim's own consequence is Minor. | Recorded as Minor. | group_F.md | F-02 | no (first recorded verdict) |
| 6 | Appendix B lacked volumes and pages for several sources. | Completed from the reference list and the Crossref records. | 06_synthesis.md | none | no |
| 7 | prompt.md listed "Later instructions: None", but the coordinator's resumption message is a later instruction. | Recorded it verbatim. | prompt.md | none | no |
| 8 | E-04 was first recorded as Major, on the view that a narrower form stands. On re-reading, the only statement that stands is the premise ξ < column width, which is a separate claim (E-03) and not a narrower form of the explanation. The rubric makes a headline claim that does not stand Critical. The validator also flagged the inconsistency, but the change rests on this reasoning, not on the flag. | Severity changed to Critical. Strongest reading and summary revised. Added as a Critical finding in synthesis §3.1. | group_E.md, claims.json, 06_synthesis.md | E-04 | severity Major → Critical (verdict unchanged) |

Final sweep: no source was marked as an error. A search of the phase files for C-009 and C-012 finds them only in statements marked unverified, or as one basis among others for Minor verdicts (B-08, C-08).

## 7. Outcome

Citation verification: partial.
Sources still unverified, and the statements that rest on them:
- **C-009 (ref. 29).** The ref. 29 half of C-08's literature check, and the synthesis note on ref. 29's title (which comes from the record only).
- **C-012 (ref. 23).** The literature side of B-08 (structure-zone classification), and whether the 2024 corrigendum matters.

Other limits:
- **Not checked against full text.** The exact form of Eq. 2 (WHH) was not compared with the full text of refs. 26–27.
- **Own judgement.** The Si(311) position used in B-group and Topic 5, and the reduced-activation-energy method in Topic 1 and P-24, are my own judgement and are marked as unverified where they appear.
- **Text addressed to AI.** The paper contains no text addressed to reviewers or AI systems.
