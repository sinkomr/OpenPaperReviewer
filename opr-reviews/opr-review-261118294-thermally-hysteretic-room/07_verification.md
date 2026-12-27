# Verification log

Done in a fresh context: no (no sub-agent tool was available in this run, so the whole method, Phase 7 included, was run by one agent; SKILL.md allows this). Number of sub-agents used: 0.
Web access: yes
Resumed run: no (the output folder did not exist at the start).

## 1. Sources

All eight sources were re-checked with `scripts/verify_citations.py` on `citations.json`: 8 matches, no correction or retraction reported. Supporting quotations for C-001 to C-005 were compared with the text fetched in this run (Nature full-text pages for C-001, C-002, C-005; arXiv PDFs for C-003, C-004).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Lv et al., Nat. Commun. 17, 7123 (2026) | metadata | could not open (content not read; record valid) | none | kept as unverified; no verdict rests on it (B-07, D-08 judged on the paper's own evidence) |
| C-007 | Lv et al., Nat. Mater. 25, 420 (2026) | metadata | could not open (content not read; record valid) | none | as C-006 |
| C-008 | Dong et al., arXiv:2602.09855 | metadata | could not open (content not read; record valid) | none | as C-006 |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | V_abb ratio ≈ 4.6 at 340 K | 4.64 | 3.25 / 0.70 (Fig. 3(c), µV at 5 mA) | yes (paper: 4.7) |
| C-06 | V_aaa ratio ≈ 4.9 at 340 K | 4.87 | 7.3 / 1.5 (Fig. 3(d)) | yes |
| C-04 | ρ ratio at 340 K ≈ 3.35, cubed ≈ 37 | 3.35; 37.6 | 33.5 / 10 mΩ cm (Fig. 1(d)); 3.35^3 | yes |
| C-04 | implied χabb ratio ≈ 0.13 vs Fig. 4(a) ≈ 0.11 | 0.125; 0.107 | 4.7 / 37.6; 0.008 / 0.075 | yes (within reading error) |
| D-preamble | σ_bb^2 ≈ 0.9-1.0 × 10^3 Ω^-2 cm^-2 at ρ ≈ 31-34 mΩ cm | 0.87-1.04 × 10^3 | (1/0.034)^2 = 865; (1/0.031)^2 = 1041 | yes |
| D-02 | ξ (warming) ≈ -8.2 × 10^-8 V^-1 cm^3 Ω^2 | -8.2 × 10^-8 | (-15.8 + 2.7) µm V^-1 / 16 × 10^3 = -0.82 µm V^-1 per 10^3; × 10^-4 V^-1 cm per µm V^-1 / 10^3 | yes |
| D-03 | skew term at σ^2 = 1 × 10^3 ≈ -0.82 µm V^-1, ≈ 23% of total | -0.82; 23% | -8.2e-8 × 1e3 = -8.2e-5 V^-1 cm = -0.82 µm V^-1; 0.82 / (0.82 + 2.7) | yes |
| D-03 | total at 300 K warming ≈ -3.5 µm V^-1 vs Table S1 3.581 | -3.52 | -0.82 - 2.7 | yes |
| D-03 | cooling at 300 K (σ^2 ≈ 4.2 × 10^3): skew ≈ -2.1, total ≈ -5.3, ≈ 40% | -2.14; -5.34; 40% | -5.1e-8 × 4.2e3 = -2.14e-4 V^-1 cm; -2.14 - 3.2; 2.14/5.34 | yes (Table S1: 6.108; difference within σ^2 reading) |
| D-03 | skew equals η on warming at σ^2 ≈ 3.3 × 10^3 (380 K) | 3.29 × 10^3 | 2.7 / 0.82 | yes |
| D-03 | skew equals η on cooling at σ^2 ≈ 6.3 × 10^3 (≈ 315-320 K on the cooling branch, ρ ≈ 12.6 mΩ cm) | 6.27 × 10^3 | 3.2 / 0.51; (6.27e3)^-0.5 = 0.0126 Ω cm | yes ("above about 320 K" consistent with Fig. 1(d) cooling ρ ≈ 12 mΩ cm near 320-330 K) |
| D-03 | skew term at 400 K warming ≈ -12 µm V^-1 | -12.1 | -8.2e-8 × 14.7e3 = -1.21e-3 V^-1 cm | yes |
| A-06, B-04 | ≈ 4 mW per contact at 5 mA | 3.75 mW | (5e-3 A)^2 × 150 Ω | yes |
| B-02 | allowed/forbidden ≈ 4 (I ∥ b) and ≈ 10 (I ∥ a) at 300 K | 4.4; 9.6 | 3.5/0.8; 7.7/0.8 (Fig. 2(a,b)) | yes |
| B-03 | forbidden/allowed ≈ 0.23 (300 K), ≈ 0.55 (100 K) | 0.23; 0.56 | 0.8/3.5; 15/27 | yes |
| C-05 | χabb/Table S1 branch ratio at 100 K ≈ 4.6-4.9 | 4.85 | 54.1 / 11.15 | yes ("about 4.6" in C-05 text read from Fig. 4(a): 0.16/0.035 = 4.6; both quoted) |
| E-06 | TaIrTe4 300 K vs EuTe4: about three orders | 760-1300× | 3.581/0.0047; 6.108/0.0047 | yes |
| D-preamble | 1 µm V^-1 = 10^-4 V^-1 cm | 10^-4 | 1 µm = 10^-4 cm | yes |

## 3. Quotations

All 38 claim texts in `claims.json` were compared programmatically with the paper's text layer (ligatures normalised; runs of four or more plain words checked), and all matched; the passages with typeset sub- and superscripts were compared by eye against the rendered pages (pp. 2-4, SI pp. 9-20). Locations were checked against the rendered pages. Quotations from the SI (SI Note 4 "Joule heating ... thermoelectric voltage along the primary current path") were checked against p. 13 of the PDF. No mismatch found.

## 4. Consistency

Verdict, severity and confidence of all 38 claims agree between the Phase 3 files, Appendix A of the synthesis and `claims.json` (claims.json was generated from the Phase 3 files by script and compared with Appendix A by eye). Count: 15 Supported, 14 Partially Supported, 7 Unsupported, 2 Contradicted, 0 Cannot Evaluate. Every headline claim that does not fully stand (B-05, C-04, D-01, E-06, E-08, E-09) is Partially Supported with severity Major, as the rubric requires; no Critical severity was assigned.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-04 (thermal artifacts) | V_abb is nearly frequency independent and transverse; Joule heating mainly produces longitudinal gradients (SI Note 4), so V_abb is a reliable NLHE probe. | yes: frequency independence is expected for thermal 2ω signals below the thermal cutoff; transverse thermoelectric voltages arise from asymmetric contact heating (~4 mW per contact) or misalignment, which the paper itself invokes for the forbidden components (B-03) | none |
| B-05 (persistence to 400 K) | The quadratic transverse signal at 400 K is unambiguous. | yes: the observation is credited; only its full identification as intrinsic NLHE is narrowed | none |
| B-02 (symmetry at 300 K) | Fig. 2 is the definitive measurement; Fig. 3(b) is a different panel format. | partly: the V_baa values of Figs. 2(b), 3(b), 3(d) cannot all describe the same 300 K warming state; the review does not say which is right and keeps Partially Supported, not lower | none |
| C-03 (symmetry over cycle) | "in principle" signals that the relation is approximate; the forbidden signals come from misalignment. | yes: the figure shows the forbidden components equal to or larger than the allowed ones at named temperatures, which is not approximate; the misalignment explanation is unquantified (B-03) | none |
| C-04 (CDW link) | χ itself is hysteretic (Fig. 4(a)), so the link is not only through ρ. | yes: credited in the strongest reading; the verdict stays Partially Supported because of B-04 and "undoubtedly" | none |
| C-05 (convergence) | Branches converge near 200-260 K like ρ. | yes: noted; the inference to "intrinsic" does not follow | none |
| D-01 (scaling) | The cooling branch is clearly linear over eight points. | yes: credited; the verdict is Partially Supported for that reason | none |
| D-03 (skew dominance) | η includes side-jump, an extrinsic mechanism, so "extrinsic dominates" still holds. | yes, considered: the claim names "skew scattering" specifically, and the next sentences call η "a negligibly small intrinsic contribution", so the paper reads η as small, which its own numbers contradict at 280-360 K | none |
| D-08 (polarisation flips) | ρ is the same on both branches below 200 K while χ differs, so a polar reconfiguration is the natural reading. | yes: credited as the one observation pointing that way; verdict stays Unsupported because no measurement tests it | none |
| E-06 (comparison) | "Representative" WTe2 values are a common benchmark regardless of temperature. | yes: the sentence says "room-temperature responsivities exceeding", and low-temperature WTe2 values (15, 44, 91 µm V^-1) exceed EuTe4 | none |
| E-08 (novelty) | The claim is about "giant and tunable" bulk NLHE; BaMnSb2 is not tunable and uses microscale devices. | yes: that is the narrower statement the review says stands | none |
| E-09 (platform) | Ref. [36] shows optical switching of polar states in EuTe4, so tuning routes exist. | yes: noted; this paper does not demonstrate them | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 quotation was a LaTeX-garbled rendering of the source passage | replaced by a verbatim plain-text sentence from the source; the original passage moved to the note | citations.json | none | no |
| 2 | C-07 was written in the short block form despite a non-Supported verdict | rewritten in the full form with the same verdict | 03_scrutiny/group_C.md | C-07 | no |
| 3 | D-05 literature sentence was garbled ("gapless-free") | reworded | 03_scrutiny/group_D.md | D-05 | no |
| 4 | Synthesis lacked section 5 | added "Concerns raised at intake: not applicable" | 06_synthesis.md | none | no |
| 5 | Extraction headline list included two non-headline claims (artifact exclusion, skew-scattering interpretation) | revised to the claims the title, abstract and summary depend on | 00_extraction.md | B-04, D-03 (non-headline) | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006, C-007, C-008 (Refs. [39], [40], [42]), cited only in B-07 and D-08 as what the paper invokes; both verdicts (Unsupported) rest on the paper's own evidence, not on these sources.
