# Verification log

Done in a fresh context: yes (a separate sub-agent that had the phase files and the paper but not the reasoning that produced them; it re-derived numbers and re-read figures itself)
Web access: yes (arXiv and Crossref reachable; publisher sites and Europe PMC were not tried beyond what the review had logged)

## 1. Sources

Eleven sources are in `citations.json` (C-001 to C-011). Four arXiv full texts (C-001, C-002, C-003, C-004) were downloaded and searched in this phase; every recorded quotation was found in them. The Crossref record of C-005 (with its abstract) was opened. Records of all ten identifiable sources were looked up with `verify_citations.py`: 10 match, 1 has no identifier (C-011). Only sources whose result is error or could not open are listed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Saha et al., PRB 107, 155105 (2023) [27] | full text (Phase 4 had logged abstract level) | error | other | Patched in place. Phase 4 said the source reports no field-induced change of capacitance and does not tie the effect to short-range correlations. Both are wrong: the authors attribute a dielectric anomaly near 155 K (above TN = 50 K) to short-range correlations and structural distortion, and report a "very small but significant" difference between the capacitance at 9 T and 0 T near 155 K (Fig. 6c). F-04 stays Partially Supported (Minor): the compound orders at 50 K and there is no low-temperature field sweep. |
| C-006 | Avdeev et al., Inorg. Chem. 58, 16823 (2019) [22] | metadata (Crossref; no abstract in the record) | could not open | – | Stays unverified. A-03 and A-04 are Cannot Evaluate / Partially Supported, Minor, and rest on the paper's own Table S1, not on [22]. |
| C-007 | Xu et al., PRB 108, 174432 (2023) [31] | metadata (Crossref; a title search of the arXiv API found no preprint) | could not open | – | Stays unverified. F-05 is judged on [30] alone. |
| C-008 to C-011 | Gond et al. [26]; Rodríguez-Carvajal [24]; Zhang et al. [21]; JCGM 100 | metadata (C-008, C-009, C-010); none (C-011) | could not open | – | Added to the table as unverified. They are background or checklist benchmarks; no Major finding or Contradicted verdict rests on them. |

Valid: C-001, C-002, C-003, C-005 (4 sources). C-004 is valid after the correction above. Opened and checked in this phase: 5 sources at full text or abstract (C-001 to C-004 at full text, C-005 abstract) plus the records of 10.

Checks on what the review says a source does or does not contain:

- C-002 reports no heat capacity: the words "heat", "specific" and "calorim" occur nowhere in the full text (checked in both layout and reading-order text). True. Its Curie–Weiss window (100–300 K), μeff ≃ 5.5 μB, Θ ≃ −22.5 K, TN = 3.44 K, metamagnetic transitions at about 10 and 30 kOe at 2 K, and the CEF remark are in the text. Only v1 exists (arXiv abs page).
- C-001: short-range order "confirmed by NPD", the broad specific-heat anomaly at about 5 K with kinks at about 6 and 3.5 K, the dc feature at about 3 K, correlation lengths 60 ± 2 and 350 ± 11 Å, and no frequency dependence in ac χ are all in the text.
- C-003: the 70 % of 2R ln 2 and "further decreases with increasing field", the critical field 8.4 T, TN ≈ 27 K, and the Na2Zn2TeO6 reference crystal are in the text; the source does not call the material a quantum spin liquid.
- C-005: the Crossref abstract contains the quoted paramagnetic-regime magnetoelectric statement and the ordering near 0.6 K. Only the abstract was read.

## 2. Numbers

All derived from the paper's stated values; figure values re-read from new 300 dpi crops in `/root/opr-work/S0018/verify/img/`.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, Table S1 geometry (Major-adjacent: A-03 headline) | V = 569.5 Å3 | 569.48 Å3 | metric tensor G from a = 6.3919, b = 9.4003, c = 10.9539 Å, α = 64.644°, β = 86.107°, γ = 73.594°; V = √det G, and closed form abc√(1 − cos²α − cos²β − cos²γ + 2cosαcosβcosγ) gives the same | yes |
| A-03 | 24 atoms, 557.7 amu, 1.63 g cm-3 (23.7 Å3 per atom); 0.81 g cm-3 without inversion images | 24 atoms; 557.71 amu; 1.626 g cm-3; 23.73 Å3 per atom; 0.813 g cm-3 | 12 listed sites plus their inversion images (−x,−y,−z); masses Na 22.990, Co 58.933, P 30.974, O 15.999; ρ = M·1.66054/V | yes |
| A-03 | nearest O to Co1 at 2.57, 2.76, 2.76, 2.78 Å; each P has two O within 1.9 Å (1.72–1.80 Å) | 2.574, 2.761, 2.763, 2.779 Å; P1: 1.731, 1.800; P2: 1.715, 1.767 Å | d² = Δᵀ G Δ over lattice translations −2..2, inversion images included | yes |
| A-03 (not stated before) | – | shortest Co–Co 3.07 Å (Co1 to its inversion image), next 5.55 Å | same method | added to the block |
| C-02 | 84 % of R ln 2 | R ln 2 = 5.763 J mol-1 K-1; 4.848/5.763 = 84.1 % | R = 8.31446 | yes |
| C-03 | missing entropy below 2 K: n = 3 gives 1.9 (117 %), n = 5 gives 1.1 (104 %), n = 8 gives 0.7 (96 %); total below R ln 2 only for n ≳ 6.2 | 1.90 (6.75, 117 %); 1.14 (5.99, 104 %); 0.71 (5.56, 96 %); n > 6.23 | Cmag(2 K) = 2.85 × 2 = 5.70; for C ∝ Tⁿ the entropy below 2 K is C(2 K)/n; threshold n = 5.70/(5.763 − 4.848) | yes (input Cmag/T = 2.85 re-read from Fig. 3c: 2.85) |
| C-01 | N1 + N2 = 11.27 | 4.60 + 6.67 = 11.27 | – | yes |
| B-02, B-04 | g_eff = 4.2–6.2; M(9 T) = 3.12, 2.50, 2.10 | g = 2M = 6.24, 5.00, 4.20; M(9 T) re-read from Fig. 2a: 3.11–3.12 (H∥a), 2.49–2.50 (⊥), 2.11 (H∥c) | pixel extraction on the 300 dpi crop | yes |
| B-04 | doublet μeff = 5.40, 3.64, 4.33 μB; fitted Curie constants 1.42, 2.00, 1.88 times larger | 5.40, 3.64, 4.33; (6.45/5.40)² = 1.43, (5.15/3.64)² = 2.00, (5.93/4.33)² = 1.88 | μeff = g√(S(S+1)) = 0.866 g | yes |
| B-04 | orientation average 5.87 μB; unquenched L = 3, S = 3/2: 5.20 μB; J = 9/2 alone: 6.63 μB | 5.868; √27 = 5.196; (1 + (24.75 + 3.75 − 12)/49.5)·√24.75 = 6.633 | – | yes |
| C-05 | Zeeman ≈ 13 K at 4.5 T for g_eff ≈ 4.2; M(4.5 T, H∥c) ≈ 1.7 of 2.1 μB | 12.7 K; M = 1.67 μB (Fig. 2a, pixel read) | 4.2 × 0.6717 K T-1 × 4.5 T | yes |
| D-05 | |θCW|/T*: 5.3–11.4 for 4 K; 7–19 for χ maxima 2.4–3.0 K; 10–21 for 2.2 K | 5.3, 9.8, 11.4; 7.1 (21.22/3.0) to 19.0 (45.5/2.4); 9.6 to 20.7 | – | yes |
| D-05, F-06 | CaCoV2O7 |Θ|/TN = 6.5 | 22.5/3.44 = 6.54 | – | yes |
| D-01 | χ maxima 3.0, 2.9, 2.4 K; drops 30 %, 18 %, 5 % below the maximum at 0.1 T | maxima about 3.05 (d), 2.9 (e, by eye), 2.4 K (f); drops 29.5 %, 17 %, 5 % | re-read on 2× enlargements of Fig. 2d–f (0.298 → 0.21; 0.21 → 0.175; 0.285 → 0.27 emu mol-1 Oe-1) | yes (e: 17 % vs 18 %, within reading error) |
| D-03, D-01 | Cmag/T crossing at 4.0 ± 0.3 K; heat-capacity maximum at 2.2 K with three points below | crossing at 4.0 K (Fig. 3c); inset maximum at 2.2 K, lowest point 2.0 K | read on the 300 dpi crop of p. 5 | yes |
| E-03 | −0.118 ± 0.005 % at ±9 T (H∥a); +0.015 % at about 2.3–3 T; H∥c −0.03 % | −0.118 %, +0.015 %, −0.03 % | read on Fig. 4a crop | yes |
| E-05 | Fig. S2c: about −0.38 % near −8 T and about −0.4 % near +8 to +9 T, "three times" −0.118 % | smoothed trace: −0.36 % at −8 to −8.5 T; −0.23 % at +7 to +8 T; −0.3 to −0.35 % at +8.5 to +9 T; last points spike to −0.45 % (−9 T) and −0.5 % (+9 T); ratio to 0.118 % is 1.9–3.1, not 3.4 | pixel extraction on a 300 dpi crop; axis 0.3 to −0.6 % over the frame, H from −11 to 11 T | no for the positive-field side and the "three times"; corrected to −0.25 to −0.35 % and "two to three times" (see section 6) |

Not recomputed: the Debye-lattice contribution of 0.17 J mol-1 K-1 to the entropy (needs the raw data, which are not available), and the 1.4–2.0 range uses the values above.

## 3. Quotations

`build_claims.py` matched 36 of 40 claim texts exactly against `paper_raw.txt`; the four it could not match were checked by hand. B-06 and C-01 match once line-break hyphenation is removed ("spin-only" is printed "spinonly", "two-component" is "twocomponent" at a line end). D-03 and E-05 each run across a page break and a figure in the reading-order text (p. 4 to 5 and p. 5 to 6); both were read on the page images and are verbatim ("…at which the" / "magnetic susceptibility reaches its maximum."; "…suggest-" / "ing a dominant off-diagonal magnetodielectric response."). All other quotations from the paper in the phase files (including those in the scrutiny blocks of the Major findings) were checked by a script against the reading-order text after normalizing whitespace and hyphens; the unmatched strings were fragments between quotation marks, headings or quotations from the outside sources, which were checked against the downloaded source texts or the Crossref record (the only difference is the accent in "Néel" and a non-breaking hyphen). No claim text was non-verbatim and none was mislocated.

## 4. Consistency

Verdict, severity, confidence and tier in the Appendix A table of the synthesis were compared by script with `claims.json` built from the registry and the blocks: no differences (40 rows). The only changes of a verdict or severity in this phase are the E-05 verdict (below), after which block, synthesis and `claims.json` agree. The group E summary counts and the synthesis text were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (headline, Partially Supported; Major by the headline rule) | "Approximately 4 K" is the onset scale below which χ departs from Curie–Weiss and Cmag/T bends, not the position of a maximum (Sec. III.E: "broad anomaly near 4 K"; Fig. 3b,c). | yes, I-1 ("What stands: correlations grow below about 4 K") | none | – |
| D-02 (Unsupported, Major) | The wording is "more likely" and rests on the missing λ-type sharp feature (Sec. III.C); the maximum at 2.2 K is rounded, and field suppresses it. | yes, I-1 and D-02 block (three points below the maximum, χ drops 30 % within 1 K for the easy axis, dM/dH peaks) | none | – |
| D-05 (headline, Partially Supported; Major) | Sec. III.B already attributes μeff to orbital contribution, and a ratio |θCW|/T* of 5–11 is the usual frustration index; no model is needed for "large separation". | yes, I-2 (crystal-field window, ratio 7–19 with the real maxima, comparable ratio 6.5 in an ordering magnet, [32]) | none | – |
| D-07 (Unsupported, Major) | The sentence says "natural origin", a hypothesis; Sec. III.A already shows the structure and lists "geometric frustration associated with the nearly triangular network". | yes, I-2 and the D-07 block | none; kept Major: the abstract states the mechanism ("competing interactions within the coupled-dimer network") as a result, and it needs the exchange evidence it lacks. A hedge to "a possible origin" would leave only a Minor point, but the paper does not make it. | – |
| C-05 (Unsupported, Major) | The abstract says "suggesting", and [30, 31] report the same field-reduced entropy in Co2+ honeycomb magnets. | yes, I-3 (Zeeman polarization, Cmag/T falls with field below 4 K; [30] reads the decrease as fluctuations) | none | – |
| E-01 (headline, Partially Supported; Major) | "Closely follows" is qualitative: Fig. 4a has structure at the field of the dM/dH kinks (Sec. III.D, "characteristic kink … close to the anomaly observed in the M-H curve") and a plateau at saturation. | yes, I-4 (non-monotonic Δε against monotonic M; no overlay or M² scaling) | none | – |
| E-02 (headline, Partially Supported; Major) | Fig. 4b shows the field effect setting in below 4 K and Fig. S2 shows more configurations; a field-dependent capacitance at 2 K is by definition magnetodielectric coupling. | yes, I-4 (no loss, frequency, geometry or contact checks; −0.12 % is small) | none | – |
| E-05 (was Contradicted, Major) | The claim is about E∥c, where H∥a is four times H∥c (Fig. 4a). Fig. S2 is "additional measurements" on a different electrode configuration (E∥a, Sec. II.C) and is smoothed (caption: 20-point average) and noisy (about 0.1 % peak to peak); the largest values of S2c at ±9 T are single end-points. Besides, the wording is "suggesting". | partly: the review named the noise and the electrodes, but its stated −0.4 % and "three times" rested on the end spikes; the smoothed positive-field trace is −0.23 to −0.35 %, i.e. 2–3 times −0.118 %, and on the positive side the excess is about twice the noise. | verdict lowered: Contradicted → Partially Supported; severity kept Major | Fig. S2 caption (smoothing, two configurations only); Sec. III.D, p. 5, first paragraph and p. 6 caption of Fig. 4 (E∥c measured in the same configuration for H∥a and H∥c); Sec. II.C (E∥H∥a is a different electrode orientation). The narrower statement established: for E∥c, H∥a gives about 4 times H∥c; that the off-diagonal channel is dominant is not shown, and the paper's own Fig. S2c has a response 2–3 times larger in a diagonal configuration. Severity Major is kept because the Introduction lists "dominated by the off-diagonal configuration" among the main results and it must be narrowed. |
| E-06 (Unsupported, Major) | Fig. 4b: the field effect appears only below 4 K, where the paper puts the onset of short-range correlations, and Sec. III.D cites [27, 28] as precedents. | yes, I-4 and the E-06 block (polarized paramagnet alternative, marked as speculation; [28] attributes its effect to magnetoelastic and piezoelectric coupling) | none. After the C-004 correction: [27] does tie its dielectric anomaly to short-range correlations, but above an ordering at 50 K and not in a field sweep; this does not test the alternative, so Unsupported stands. | – |
| F-01 (headline, Partially Supported; Major) | The abstract and Sec. III.E state "platform" as a consequence of the anisotropic antiferromagnetic correlations, the effective doublet and the capacitance change, each of which is shown. | yes, section 3 and F-01 block (frustration, absence of order and intrinsic coupling not shown) | none | – |
| D-03 (Contradicted, Minor) | "Coincides" is loose for broad features; the Cmag crossover (3.5–4.5 K in Fig. 3b) and the χ anomaly overlap in a broad window. | yes, D-03 block (χ maxima 2.4–3.0 K at 0.1 T, 1 T at 2.6 K for H∥a, none above 2 K at 2–4 T; Cmag crossing 4.0 ± 0.3 K) | none. Re-read: the crossing is at 4.0 K and no field gives a χ maximum at 4 K. Contradicted rests on locations in the paper (Fig. 2d–f, 3c), Minor severity, High confidence unchanged. | – |

Headline rule: D-01, D-05, E-01, E-02, F-01 are headline claims judged Partially Supported and are Major; B-01 and B-02 are Supported; no headline claim is Unsupported or Contradicted. A-03 is a headline claim judged Cannot Evaluate with Minor and Low confidence: the rubric's headline rule does not cover Cannot Evaluate; the finding concerns the supplied Table S1, while the dimer description is the paper's citation of a previously reported structure ([22], unverified), and the paper's conclusions on frustration are rated separately (D-05, D-07). Kept; noted here for the reader.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 [27]: Phase 4 recorded abstract-level access although the full text had been read; it said the source reports no field-induced capacitance change and does not tie the anomaly to short-range correlations. The full text shows a 9 T/0 T capacitance difference near 155 K and an attribution to short-range correlations and structure. | Access set to full text, status corrected (error: other), statements rewritten; the synthesis section 6, Appendix B, Appendix C and the header line on verification updated. | `04_references/ref_27.md`, `03_scrutiny/group_F.md`, `06_synthesis.md`, `citations.json` | F-04, E-06 (support text only) | no (F-04 Partially Supported, Minor; E-06 Unsupported, Major) |
| 2 | E-05: Fig. S2c values overstated on the positive-field side (−0.4 %, "three times"); the smoothed trace is −0.23 to −0.35 % (2–3 times), with end-point spikes to −0.5 %; the contradiction was stated more firmly than that noisy, smoothed, differently wired trace allows, and the claim is hedged ("suggesting"). | Values corrected (−0.25 to −0.35 %, "two to three times"; "0.1–0.35 %" for the range of capacitance changes), caveats extended, verdict lowered to Partially Supported with the narrower statement stated; severity kept Major (see section 5). | `03_scrutiny/group_E.md` (E-02 and E-05 blocks, group summary), `00_extraction.md` (Fig. S2 reading, Q-8), `06_synthesis.md` (summary paragraph, I-4, I-5, Appendix A) | E-05 (also E-02 text) | yes: E-05 Contradicted → Partially Supported (Major, Medium) |
| 3 | A-03 block did not state the shortest Co–Co distance of the supplied table. | Sentence added with the Phase 7 recomputation (3.07 Å, 5.55 Å; no O closer than 2.57 Å to Co). No verdict change. | `03_scrutiny/group_A.md` | A-03 | no |
| 4 | Sources named in phases 1 and 5 had no entry in the citations table ([26], [24], [21], JCGM 100). | Entries C-008 to C-011 added as unverified. | `citations.json` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the superseded C-004 statements ("not a magnetic-field-induced change of capacitance", "abstract-level" for [27], "neither attributes it to short-range correlations alone") and no remaining use of "Contradicted" for E-05 or of "−0.4 %" for Fig. S2c.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 [22] (A-03 and A-04: the published structure model; both verdicts rest on the paper's own Table S1, Minor), C-007 [31] (F-05 in part; judged on [30]), C-008 [26] (A-05, Supported on the paper's own Fig. 1c), C-009 [24], C-010 [21] and C-011 JCGM 100 (background or benchmark only). C-005 [28] was read at abstract level only (F-04, E-06; the statement attached to it is the abstract's). No Contradicted verdict (D-03 only) and no Major finding rests on an unverified source.
