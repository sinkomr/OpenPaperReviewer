# Verification log

Done in a fresh context: yes (a separate agent with the skill files, the review folder, the paper text and renders, and the text of sources C-001 to C-005; it had not seen the reasoning behind the review)
Web access: yes

Order followed: `verify_citations.py` on `citations.json` (record lookup; after the identifiers of C-003 and C-004 were changed from the arXiv preprint to the journal DOI, 9 of 9 records match; no correction or retraction notice returned), then `build_claims.py --paper … --write` (40 claims; 39 texts found exactly, F-02 checked by hand; 0 problems), then the reading steps.

## 1. Sources

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | [19] Benlemqwanssa et al., Phys. Rev. Appl. 22, 064059 (2024) | metadata | could not open | none | stays unverified; A-02, A-03, B-02, E-07 keep Medium confidence; no Major finding rests on it |
| C-007 | [21] Lunczer et al., Phys. Rev. Lett. 123, 047701 (2019) | metadata | could not open | none | stays unverified; F-01 (HgTe part) is also covered by [12] (C-001) |
| C-008 | [43] Shekhar et al., ACS Appl. Mater. Interfaces 14, 33960 (2022) | metadata | could not open | none | stays unverified; the permittivities it supports (15–20) are the paper's own values on p. 3, used in the B-04 capacitance estimate |
| C-009 | [50] Albertin and Pereyra, Microelectron. Eng. 77, 144 (2005) | metadata | could not open | none | stays unverified; as C-008 (permittivity 5–6) |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). For each, the local text copy was searched for the quotation in `citations.json` (found, allowing for column and hyphenation breaks of the two-column PDFs of [36] and [55]; the quotation was also read in their abstracts). The sources behind the Major findings were read again for the specific statements:

- C-001 ([12]): "an insulating bulk with a resistivity of approx. 2 MΩ/sq for HB10a and even more than 100 MΩ/sq for HB70a" (SI, bars of 10 and 70 µm); quantization thresholds Tc = 40 K (3 µm) and 60 K (1 and 2 µm); "the achieved quantization up to 60 K ... stems from device-to-device variations in the residual bulk conductivity"; hysteresis "limits the applicability of the gate training at elevated temperatures". All support E-01, E-02, E-03, B-04 as used. One wording was too loose (the two bars differ in length, and ">100" is a bound); corrected, see section 6.
- C-002 ([46]): the SI sentence is "a sudden increase of the backscattering length from about 6 µm to 8 µm ..., hardly explainable, or, more simply, as the onset of an additional parasitic edge conduction channel", at one back-gate voltage (VBG = 12 V) of a dual-gated device. The review had stated it as a general reading of "an increase of λ from 6 to 8 µm"; corrected to say it is a sudden jump and an analogy.
- C-003 ([36]): abstract states that the activation energy is half the gap in the disorder-free case and that "only the highest-temperature regime exhibits an activation energy that reflects the band gap"; low-temperature conduction by activated or Efros–Shklovskii hopping between puddles. Supports D-01 and D-04 as used.
- C-004 ([44]): τq improves by 50 % (0.08 to 0.12 ps), transport time constant; the decrease of τq below Vmin < −5 V "correlates with the appearance of the hysteresis". Supports F-01, B-07 as used.
- C-005 ([55]): K depends on the substrate dielectric constant and "increases at low ǫr and saturates for ǫr → ∞", so more screening gives weaker interaction (K nearer 1); supports F-03 as the paper restricts it to WTe₂.

Collect step: the citation ids used in phases 1 to 6 (C-001 to C-009) are all in the table and in `citations.json`; other works are named in the review only as the paper's own references that were not opened ([9], [25]/[62], [45], [59]–[61], [63]; listed in Appendix C), and none carries a verdict or a severity.

Phase 4 gave a quotation and URL for C-001 to C-005; none for C-006 to C-009 (metadata only).

## 2. Numbers

Values read off figures were re-read at 300 dpi for Fig. 2 (λ and Vg,min of the maxima), Fig. 4 (a inset, b, c) and Fig. S1; they agree with `00_extraction.md` within the stated reading uncertainty (Fig. 4c: −5 V 37.5 meV, bar about 34.3–42.9; untrained point 35.6, bar 30.9–37.5; Fig. 4b: 1.6 at 80 K, 1.3 at 95 K; Fig. S1: Gedges at the CNP minimum about 13 and 19 µS, about 100 µS or more at ±1–2 V from it).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03; B-04 (λ from Fig. S1) | 5.0 and 7.4 µm | 5.03 and 7.36 µm | Ge = Gedges·L/2 = 13 × 15 = 195 and 19 × 15 = 285 µS·µm; × 25.813 kΩ | yes |
| B-04 (HfO₂/SiO₂ Ge) | +46 % | +46 % | 19/13 = 1.46 | yes |
| B-04 / I-1 (capacitance per area) | 4.0 × 10⁻⁴ and 1.0 × 10⁻³ F/m² | 3.99 × 10⁻⁴ and 1.07 × 10⁻³ F/m² | C = ε0/Σ(dᵢ/εᵢ); SiO₂/Si₃N₄: 100/5.5 + 40/10.9 + 5/15.7 = 22.2 nm; HfO₂: 75/17.5 + 3.67 + 0.32 = 8.27 nm; 8.854 × 10⁻¹² / 22.2 × 10⁻⁹ and / 8.27 × 10⁻⁹ | HfO₂ value rounded low: corrected to ≈ 1.1 × 10⁻³ (1.07) |
| B-04 / I-1 / Topic 3 (charge ratio, same Vg,min) | ≈ 2.6 | 2.68 (2.3–3.1 over ε = 5–6 and 15–20) | 1.07 × 10⁻³ / 3.99 × 10⁻⁴ | no: corrected to ≈ 2.7 |
| B-04 (charge at the λ maxima) | ≈ 1.4 and ≈ 1.0 × 10¹² cm⁻², ratio ≈ 1.4 | 1.37 and 1.00 × 10¹² cm⁻², ratio 1.37 | n = C·|Vg,min|/e: 3.99 × 10⁻⁴ × 5.5 / 1.602 × 10⁻¹⁹ = 1.37 × 10¹⁶ m⁻²; 1.07 × 10⁻³ × 1.5 / 1.602 × 10⁻¹⁹ = 1.00 × 10¹⁶ m⁻² | yes (assumption C·|Vg,min| from Vg = 0 added to the text) |
| E-01 / I-2 (σb from Table S1) | ≈ 0.17 µS; floor ≈ 0.2 µS | 0.169 and 0.172 µS (5.9 and 5.8); 0.30 µS (3.3); floor 0.13 µS / (20/30) = 0.195 µS | 1/5.9 MΩ; Gb = σb W/L | yes |
| E-03 / I-4 (thermal drop) | ≈ 245×; ≈ 450× | 245; 445 | 4.9/0.020; 4.9/0.011 | yes |
| E-03 / I-4 (σb at 80 K) | 50 µS/□ | 50 | 1/0.020 MΩ | yes |
| E-03 / I-4 (Ge) | 201 and 302 µS·µm | 201.5 and 302.2 | λ/(h/e²) = 5.2/25.813 kΩ; 7.8/25.813 kΩ | yes |
| E-03 / I-4 (bulk/edge ratio, W = 20 µm) | 2.5 and 1.7 | 2.48 and 1.65 | σb W/(2Ge) = 50 × 20 / (2 × 201.5) and / (2 × 302.2) | yes |
| E-03 (width for ratio 0.3) | W ≲ 3 µm | 2.4 and 3.6 µm | 0.3 × 2Ge / σb | yes (as a range) |
| D-01 / I-3 (gap change needed) | 6.5 meV (80 K), 4.3 meV (95 K) | 6.48 and 4.30 meV | 2·kT·ln(ratio): kT = 6.894 and 8.186 meV; ln 1.6 = 0.470, ln 1.3 = 0.262 | yes, but only if Egap = 2 × activation energy; that assumption was unstated: now stated, with the alternative (3.2 and 2.1 meV) |
| D-01 / I-3 (trained − untrained Egap) | +1.9 to +3.3 meV; bar 4.7 meV below | 37.5 − 35.6 = 1.9; 38.9 − 35.6 = 3.3; 35.6 − 30.9 = 4.7 | Fig. 4c readings | yes |
| D-01 / I-3 (80→95 K ratio decline) | Δ(1/kT) = 22.9 eV⁻¹; Δln = 0.21; ΔEa ≈ 9 ± 4 meV | 22.90; 0.208; 9.07 ± 4.33 meV | 1/kT = 145.06 and 122.15 eV⁻¹; ln 1.6 − ln 1.3; error √((0.1/1.6)² + (0.1/1.3)²) = 0.099 | yes; comparison value (1–1.6 meV) assumed Egap = 2Ea, now stated (alternative 1.9–3.3 meV, 1.3–1.7σ) |
| A-02 | 1.0 % and 0.7 % | 1.0 % and 0.68 % | 0.13/13; 0.13/19 | yes |
| B-03 | +100 %, +77 ± 42 %, +64 % | 2.00 ± 0.16; 1.773 ± 0.416; 7.2/4.4 = 1.64 | 5.2/2.6; 7.8/4.4; error propagation √((0.1/5.2)² + (0.2/2.6)²) × 2; √((0.9/7.8)² + (0.9/4.4)²) × 1.773 | yes |
| B-05 | 2.9σ, 2.0σ, 2.0σ | 2.87σ, 2.03σ, 1.96σ | 2.6/0.906; 2.0/0.985; 1.8/0.922 | yes |
| D-06 | ρ0 share 64 % and 72 %; total 4.6 and 2.6 | 64 %, 72 %; 4.66, 2.61 | ln ρ0 + (TM/4.2)^(1/3): 0.742 + 2.848; 1.723 + 3.406; 1.435 + 3.115 | yes |
| D-07 | ξ = 351, 405, 310 nm; R = 274, 469 nm | 350 (351 with g = 1.00 × 10⁻² nm⁻² eV⁻¹), 405, 310; 274, 469 | g = 0.1 × 17.4 / (1.44 × 120) = 1.007 × 10⁻² nm⁻² eV⁻¹; ξ = √(13.8 / (g·kB·TM)); R = ξ/3 (TM/T)^(1/3) | yes |
| D-08 | TES ≈ 49 K; κ ≈ 6–8.5 | 48.6 K; 6.1–8.5 | TES = 4.2 × 3.4²; κ = 6.2 × 1.44 / (ξ·kB·TES) | yes; the assumption that the ES exponent equals the Mott value (3.4) is now stated |
| C-04 / Topic 5 | 0.5–0.8 MΩ; 3.1 kΩ at 20 kΩ/□ | 0.47–0.78 MΩ; 3.12 kΩ | R = ρ ln(8/3)/2π = 0.156 ρ | yes |
| D-10 | ξ 310–355 nm, 12–24 % smaller | 310–357 nm; 12–24 % | 405 × √(97/TM) | yes |
| B-08 | (15 + 5.5)/2 ≈ 10 vs 16, factor 1.6 | 10.25, 16.25, 1.59 | — | yes |

I-1 also quotes "a factor of 50 or more" for [12]: 100/2 = 50 (a bound; corrected in wording).

## 3. Quotations

- All 40 claim texts were matched mechanically against the paper text: 39 exact. F-02 (the claim text spans the break "Dual-" / "gate"): compared by hand with `paper.txt` lines 64–67 and p. 2 — identical word for word ("Dual-gate electric-field tuning ... while simultaneously modifying the band structure [46]."), located correctly at Introduction, p. 2.
- Locations were spot-checked by page for B-05 (p. 4), D-01 (p. 7), E-02 (p. 10), E-03 (abstract p. 1; conclusion p. 11), A-01 (p. 3), F-02 (p. 2), F-03 (p. 5): correct.
- Every double-quoted string in all review files was matched against the paper text and the five source texts (hyphenation and page breaks normalised). Not verbatim and corrected: E-01 "complementary routes to simultaneous strengthening" (paper: "...simultaneously strengthen"); B-02 "decrease again" (paper: "decreasing again"); synthesis I-3 heading "Unchanged gap" (paper: "an unchanged bulk gap"). The remaining unmatched strings are table fragments or quotation marks paired across text, not quotations. The scare-quoted "unchanged" in the synthesis summary is a word of the paper.
- Quotations from sources (C-001 to C-005) in `citations.json` are within 40 words and were found in the source texts, as above.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the edits (no change in any verdict, severity or confidence). The 40 rows of Appendix A of the synthesis were compared by script with `claims.json` (tier, verdict, severity, confidence): no difference. Section 9 of the synthesis (8 headline claims) agrees with the headline flags and verdicts of the blocks. The verdict counts in the group summaries (A: 2/2/1; B: 4/2/2; C: 4/0/0; D: 4/6/0 + 1 Cannot Evaluate; E: 1/5/2; F: 4/0/0) add to 19 Supported, 15 Partially Supported, 5 Unsupported, 1 Cannot Evaluate, as in `claims.json`. Citation statuses in Appendix B of the synthesis (5 confirmed, 4 unverified) agree with `citations.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Major) | HfO₂ is longer in all three states, with raw resistance lower in every cycle (Fig. 1), independent of the fit; the mechanism is only "suggested", with "relative contributions ... unclear" (p. 5) | partly: B-01 and B-05 record the raw and fitted differences; the attribution to the dielectric was answered by the single pair, thickness and configuration-set differences, but the reply was not written out | answered with evidence (defence paragraph added to B-04); severity kept Major | SI S1 (p. 16): "about 100 nm of SiO₂/Si₃N₄ ... and about 75 nm of HfO₂"; Sec. 2 (p. 3): "differing only in their gate dielectrics" and one device per stack; the headline claim (abstract) is narrowed to this pair, and survives in that form |
| E-01 (Major) | "Complementary" does not need one device: dielectric lengthens the edge, training raises edge and bulk; the Corbino disk uses HfO₂ and its different wafer is disclosed (p. 5); SI S4 finds similar bulk resistivities "despite different gaps and gate dielectrics" | partly: the review said the effects sit on different devices; the disclosed wafer and SI S4 sentence were not answered | answered with evidence (defence paragraph added); severity kept Major | Sec. 2 (p. 5) discloses the different wafer, but the abstract and conclusion go on to "simultaneously"; SI S4 / Table S1 (p. 18): 5.9 and 5.8 MΩ/□ at the fit floor show no dielectric effect on the bulk; "complementary" additivity is untested; the narrowed claim survives |
| E-02 (Major) | "Elevated temperatures" refers to the bulk, shown to 95 K; the introduction frames the problem as bulk conduction | partly: the review noted edge data at 4.2 K only | answered with evidence; severity kept Major | Sec. 2 (p. 3): "We measure local and nonlocal four-probe resistances at T = 4.2 K" is a stated limitation, but the conclusion (p. 10) goes on to "even at elevated temperatures" for both channels, so the rubric's exception applies; narrowed to bulk-only at elevated temperature, which survives |
| D-01 (Major) | All slopes lie within 35.6–38.9 meV; the bars are conservative; "approximately unchanged" is hedged; the 4.2 K gain is in the hopping regime where the gap plays no role | yes for the bars and the size of the change that would matter; the hopping-regime point was not stated | answered with evidence; severity kept Major | Fig. 4c and caption (p. 8): bars are window-shift spreads (1–6 meV), not fit errors, and cannot exclude the 2–6 meV change that gives the 80–95 K ratios; abstract "despite an unchanged bulk gap" is about the elevated-temperature gain; narrowed to "unchanged within a few meV" it survives |
| E-03 (Major) | An outlook ("promising route"), qualified in the conclusion by "continued improvements in material quality" and "this material system"; SI S4 names material quality as the main limit; bulk gains are shown to 95 K; [12] showed edge quantization to 60 K | partly: the review said the outlook is not contradicted but did not note the conclusion's qualification | answered with evidence; severity kept Major | p. 11 conclusion carries the qualification but the abstract sentence (p. 1) does not; no edge or Hall-bar datum above 4.2 K; with the paper's own numbers the bulk conductance exceeds the edge at 80 K (E-03 calculation, recomputed above); narrowed to the qualified bulk-gain version it survives |

Severity re-rated from the rubric's tests alone: B-04, E-01, E-02, D-01 and E-03 each need a headline claim to be narrowed, none is a stated-and-respected limitation or a gap that leaves every conclusion standing, and none makes a headline claim fail in every form its evidence supports; all five remain Major. No change of verdict or severity.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | HfO₂ capacitance given as ≈ 1.0 × 10⁻³ F/m² and the charge ratio as ≈ 2.6; unstated assumptions (cap permittivity, charge from Vg = 0) | ≈ 1.07 × 10⁻³ F/m², ratio ≈ 2.7 (2.3–3.1 over the paper's permittivity ranges); assumptions stated | `03_scrutiny/group_B.md`, `06_synthesis.md` (I-1), `05_methods.md` (Topic 3) | B-04 | no |
| 2 | [12] described as 2 to above 100 MΩ/sq "in nominally similar bars" / "one device 50 times another" | two bars of 10 and 70 µm length, "more than 100" a bound, and [12]'s own attribution to device-to-device variation | `03_scrutiny/group_B.md`, `03_scrutiny/group_E.md`, `06_synthesis.md`, `04_references/ref_12.md` | B-04, E-01 | no |
| 3 | [46] described as reading "an increase of λ from 6 to 8 µm" as a parasitic channel | a sudden jump at one back-gate voltage of a dual-gated device, "hardly explainable" or "more simply" a parasitic channel; stated as an analogy | `03_scrutiny/group_B.md`, `06_synthesis.md`, `05_methods.md` (Topic 2), `04_references/ref_46.md` | B-04 (A-03 alternative) | no |
| 4 | Rise of Gedges off the CNP offered as evidence of a parasitic channel without noting that the bulk turns on there | caveat added (fit can trade edge against bulk; λ taken at the CNP minimum) | `03_scrutiny/group_B.md`, `06_synthesis.md` | B-04 | no |
| 5 | D-01 sensitivity assumed Egap = 2 × activation energy without saying so; "one third to one half" ambiguous | assumption and alternative (3.2 and 2.1 meV; 1.9–3.3 meV comparison, 1.3–1.7σ) stated; fractions given per temperature | `03_scrutiny/group_D.md`, `06_synthesis.md` (I-3) | D-01 | no |
| 6 | D-08 estimate used the Mott exponent for the ES fit without saying so | assumption stated | `03_scrutiny/group_D.md` | D-08 | no |
| 7 | Three non-verbatim quotations of the paper | E-01 "simultaneously strengthen"; B-02 "decreasing again"; I-3 heading "An unchanged bulk gap" | `03_scrutiny/group_E.md`, `03_scrutiny/group_B.md`, `06_synthesis.md` | E-01, B-02, D-01 | no |
| 8 | Defence replies not written out; the conclusion's qualification of the 77 K outlook and the disclosure of the different wafer not mentioned | defence paragraphs added to the blocks of B-04, D-01, E-01, E-02, E-03; one sentence each added to I-2 and I-4 | `03_scrutiny/group_B.md`, `group_D.md`, `group_E.md`, `06_synthesis.md` | B-04, D-01, E-01, E-02, E-03 | no |
| 9 | C-009 reference text in the draft table abbreviated; C-003 and C-004 identified by the preprint (year mismatch in the lookup) | full title; journal DOIs used (records match) | `citations.json` | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; no source was marked as an error (the two wording corrections above concern the statements made about C-001 and C-002, whose sources support the corrected statements).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([19], the multiprobe method: A-02, A-03, B-02, E-07, Medium confidence; the method is described in [12] and [46], which were read); C-007 ([21], prior HgTe gate training: F-01 for its HgTe part, also covered by [12]); C-008 ([43], εr of HfO₂) and C-009 ([50], εr of the SiO₂/Si₃N₄ stack): the permittivity values the paper uses and the B-04 capacitance estimate take from the paper's p. 3. No Critical severity or Contradicted verdict exists, and no Major finding rests on an unverified source for its verdict.
