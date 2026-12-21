# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method (phases 0–7) ran in one agent, as SKILL.md allows. The checks below were run as separate passes over the written files, with scripts where possible, but by the same agent that wrote the review.
Web access: yes

## 1. Sources

All nine sources' records were re-checked with `scripts/verify_citations.py citations.json` (9 matches, no correction or retraction notices). Supporting quotations were compared with the abstracts as fetched (OpenAlex / Semantic Scholar).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Markowitsch et al. 2004 (ref. 9) | metadata | could not open | none | kept as unverified; F-02 Cannot Evaluate; D-02 does not rest on it |
| C-008 | Richards 1994 | metadata | could not open | none | kept as unverified pointer to standard practice; no verdict rests on it |
| C-009 | Nieva et al. 1992 | metadata | could not open | none | kept as unverified pointer (P-31); no verdict rests on it |

Valid: C-001, C-003, C-004, C-005, C-006, C-007 (6 sources, all at abstract level, each used only for what its abstract states).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, F-06, Topic 1, synthesis | incident power ≈171 mW on ≈1.09 cm² at 155.9 mW cm-2 | 1.094 cm²; 170.5 mW | π × (0.59 cm)² = 1.094 cm²; 155.9 mW cm-2 × 1.094 cm² = 170.5 mW | yes |
| E-03, synthesis | 15 nm film absorbs ≈18 % vs nearly all for 300 nm; "roughly a fifth" | 18.1 %; 98.2 %; ratio 0.18 | 1 − e^(−15/75) = 0.181; 1 − e^(−300/75) = 0.982 (reflection neglected; 75 nm = midpoint of the paper's 70–80 nm) | yes |
| E-03, F-01, F-06, synthesis | 15 nm ΔRn/ΔTc ≈0.25–0.35 Ω/K from 138.9 to 833 mW cm-2 | 0.31, 0.29, 0.27, 0.35, 0.28, 0.25 Ω/K | Read from Figs. 3(c,d): (ΔTc, ΔRn) = (4.2, 1.3), (5.8, 1.7), (5.3, 1.45), (2.6, 0.9), (6.2, 1.75), (12.7, 3.2) at 138.9, 155.9, 172.9, 241.8, 417.6, 833.0; at 87.9: (1.1, 0.5) → 0.45 | yes, after correction 1 |
| E-03 | 15 nm normal-state slope ≈0.25–0.3 Ω/K | ≈0.28 Ω/K | Fig. 3(d) Rn(90 K) = 37.5 Ω at P = 0; Fig. 3(b) zero-power curve ≈40.3 Ω at 100 K → 2.8 Ω / 10 K | yes |
| D-04 | 300 nm ΔRn/ΔTc ≈0.02 Ω/K up to dip; ≈0.05–0.08 at 181–242; ≈0.007 at 417 | 0.020, 0.018; 0.054, 0.077; 0.0065 | Figs. 2(f,g): 87.9: 0.05/2.5; 155.9: 0.22/12.0; 181.4: 0.243/4.5; 241.8: 0.46/6.0; 417.6: 0.095/14.7 | yes |
| D-04 | 300 nm normal-state slope ≈0.015–0.025 Ω/K | 0.016; 0.025 | Fig. 1(f) right axis (4.6 − 1.5) Ω / 200 K; Fig. 2(e) highest-Tc curve (1.55 − 1.45) Ω / 4 K | yes, after correction 2 |
| D-03 | onset minimum ≈74 K; Tc zero ≈71.3 K | 74.1; 71.3 | Fig. 2(g) at 400 dpi | yes |
| D-03, synthesis | 300 nm onset drop ≈12 K at dip; 15 nm ≈5.8 K | 12.0; 5.8 | 86.1 − 74.1; 81.7 − 75.9 | yes |
| C-02 | wavelength effect 0.25–0.35 K; 800 nm above neighbours by 0.05–0.15 K | onset 87.05 − 86.7 = 0.35; zero 85.3 − 84.85 = 0.45 at most; 86.95 − 86.85 = 0.10, 86.95 − 86.8 = 0.15 | Fig. 2(d) at 300 dpi | onset yes; Tc zero up to 0.45 K. Text says "0.25–0.35 K" for the whole effect and "0.1–0.4 K" in Section 2 of the synthesis; both within read-off precision (±0.05 K). Kept. |
| C-04 | photon flux 400 vs 900 nm differs by 2.25 | 2.25 | 900/400 | yes |
| C-05 | 900 nm = 1.38 eV; 500 cm-1 ≈ 62 meV | 1.378 eV; 62.0 meV | 1239.84/900; 500 × 0.12398 meV | yes |
| F-04, ref_21 | 2.3 mW/μm² ≈ 2 × 10^5 W cm-2; >5 orders above 0.83 W cm-2; ~7 above Dome I (27.7 mW cm-2) | 2.3 × 10^5 W cm-2; ratio 2.8 × 10^5; 8.3 × 10^6 | 2.3 × 10^-3 W / 10^-8 cm²; /0.833; /0.0277 | yes, after correction 3 |
| D-02, F-01 | dark onset spread ≈1 K among 300 nm data sets | 0.95 K | 87.05 − 86.1 | yes |

## 3. Quotations

All 37 claim texts in `claims.json` were compared by script with `paper.txt` (whitespace normalised, ellipses split). All matched except where pdftotext renders private-use glyphs (λ, the dot in "mW·cm-2"), splits hyphenated words across lines ("c-axis", "vortex–antivortex"), or inserts a page number (E-05); these were checked against the rendered PDF pages and are verbatim. The dot in "mW·cm-2", missing from the first transcription, was restored in D-02, D-03, D-04, E-01 (correction 4). Locations were checked against the page images. The quotations from sources were compared with the fetched abstracts and match (C-001's "VO" renders a LaTeX subscript V_O).

## 4. Consistency

Verdict, severity and confidence of all 37 claims were compared between the `03_scrutiny` blocks, Appendix A of `06_synthesis.md` and `claims.json` (claims.json is generated from the scrutiny blocks by script). No differences. Verdict counts agree: 9 Supported, 8 Partially Supported, 15 Unsupported, 1 Contradicted, 4 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-06 (Critical) | "Heating would shift Tc monotonically with power; a dip followed by a recovery cannot be thermal." | yes, in F-01 and F-06: the review does not claim the curve is thermal; it shows that the 15 nm data are quantitatively what a power-dependent offset gives, that a non-monotonic offset (e.g., from mounting, drift or history) is not excluded, and that the paper gives no measurement of sample temperature. The paper itself (p. 11) says heating cannot be excluded. | none |
| F-06 | "Fig. S5 shows ramp-rate independence." | yes, in C-01: rate independence excludes lag, not a steady offset. | none |
| E-03 (Critical) | "Substrate effects would be the same for both films, so similar behaviour shows the film is responsible." | yes: similar behaviour on the same substrate is equally expected if the substrate or holder is responsible; and the smaller suppression in the thinner film matches the paper's own penetration depth. | none |
| E-03 | "The 300 nm film's Rn does not track Tc as a rigid shift above the dip, so heating is not the explanation." | yes, in D-04: acknowledged; E-03's verdict rests on the substrate logic and absorbed-power argument, and on the 15 nm data, not on the 300 nm film. | none |
| F-07, G-02 (Critical) | "These are stated as attributions and insights, not as demonstrated facts." | yes: the abstract states the attribution without qualification and no component is isolated by measurement; severity follows the rubric rule for headline claims. | none |
| F-01 (Major) | "Two films independently show the same shape, which is a replication." | partly, in F-01: two films show a similar shape, which is why the narrower statement is accepted; each is a single sweep with unstated order, and the Dome I amplitude is within the dark-Tc spread. | none |
| C-02 (Major) | "All three Tc criteria show the same trend." | yes: they do, but they are extracted from the same curve, so they are not independent; the trend is 0.1–0.15 K at its maximum. | none |
| D-02, D-04 (Major) | "Fig. 2(e) colour scale identifies the curves." | yes, in D-04 and Topic 6: the colour scale does not let a reader assign the ≈48–50 K curve to a power in Fig. 2(g). | none |
| C-01 (Major) | as for F-06 | yes | none |
| E-07 (Major) | "The 15 nm film shows one bump at 9 T, so a-axis grains are not responsible." | partly: the 15 nm film is a different film whose a-axis content is not reported; without a dark 9 T curve of the 300 nm film the comparison does not separate illumination from grain structure. | none |
| F-04, F-05 (Major) | "These are offered as likely, not proven." | yes: the verdict judges the evidence, which is absent; severity reflects that the mechanism is a substantial conclusion of the abstract. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 15 nm ratio ΔRn/ΔTc was said to be 0.25–0.35 Ω/K "at every illuminated power"; at 87.9 mW cm-2 it is ≈0.45 (ΔTc ≈1 K) | Range stated for 138.9–833 mW cm-2 with the 87.9 value noted | 03_scrutiny/group_E.md, group_F.md, 05_methods.md, 06_synthesis.md, claims.json | E-03, F-01, F-06 | no |
| 2 | 300 nm normal-state slope given as 0.02–0.03 Ω/K | 0.015–0.025 Ω/K | 03_scrutiny/group_D.md | D-04 | no |
| 3 | Intensity ratio to ref. 21 given as "about six orders of magnitude" | "more than five orders" (≈2.8 × 10^5 vs the highest power; ≈8 × 10^6 vs Dome I) | 03_scrutiny/group_F.md, 04_references/ref_21.md | F-04 | no |
| 4 | "mWcm-2" in quotations dropped the printed dot | "mW·cm-2" | 02_claims_registry.md, 03_scrutiny/group_C.md, group_D.md, claims.json | D-02, D-03, D-04, E-01 | no |
| 5 | E-03 said both films were "mounted the same way", which the paper does not state | Removed | 03_scrutiny/group_E.md | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error).

No tier, verdict or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (ref. 9; F-02 Cannot Evaluate, and the remark in D-02 that it could not be read); C-008 (bolometer practice; benchmark for P-28 to P-30 and a pointer in E-03, F-06, Topic 1); C-009 (persistent photo-enhanced Tc; benchmark for P-31 and Topic 2). No Contradicted verdict or Critical severity rests on an unverified source.
