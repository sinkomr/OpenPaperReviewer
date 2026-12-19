# Group D: Selection of Ru and Mo

### D-01: "Ru and Mo maintain favorable transport properties"

**Claim (verbatim).** "In contrast, Ru and Mo maintain favorable transport properties" (Abstract; p. 1)

**Internal evidence.** Two meanings are available. (a) Little thickness dependence: Mo is flat (1.00, 1.20, 1.00 in Fig. 2b), annealed and as-deposited Ru fall to ≈0.71-0.84 of the 100 nm value at 30-50 nm; no uncertainties, and the κ uncertainty at 25 nm is ±45-50% (Fig. S5). (b) Absolute κσ (Fig. 3c, linear axis): Co ≈4.3-5.9e8 is highest at every thickness; annealed Ru ≈3.8-5.4e8 is second; Mo ≈3.0-3.6e8 is third, about equal to as-deposited Ru (2.7-3.6e8), above Ir (2.3-2.7e8) and W. Mo is thus mid-ranked, and Ru is first or second only after annealing. Against Cu with a liner (Fig. 3b) at 27 nm: Cu 1.1e9 (as-deposited), 3.6e8 (annealed); Mo ≈2.9e8. The paper cites Fig. 3c for "Ru, Mo and Cu" but Cu is not in Fig. 3c. The film resistivities implied by Fig. S5 (Ir ≈21, Mo ≈17 µΩ·cm at 100 nm, from κ_e = L0σT) are several times bulk (about 5 µΩ·cm, handbook values recalled), so the rank order reflects these films. Defence pass: p. 3 frames the claim as a "favorable balance between transport performance and practical integration as shown in Fig. 3c", not as the highest κσ; but Fig. 3c does not contain Cu or any integration measurement, so the balance rests on the literature arguments (D-02, D-03) and the narrowing below stays (severity kept).

**Literature.** [C-011] lists Mo, Co and Ru as promising by ρ₀λ; [C-002] ranks Ru and Mo among the leading candidates.

**Alternatives.** Film-quality differences (grain size, oxidation, Intel vs UVA process).

**Standard practice.** Rankings need uncertainties and replicated films (P-3, P-21, P-23).

**Strongest reading.** In these films Mo shows no resolvable thickness dependence between 25 and 100 nm and annealed Ru little; their absolute κσ is middle of the field (Mo) or second best (annealed Ru), below Co throughout, and the rank order within ±45% at 25 nm is not resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 2b, 3b, 3c, S5; C-011; C-002
- **Would settle it:** Fig. 3c with propagated uncertainties and replicate films, and the same measurement at 10-15 nm.
- **Summary:** "Favorable" holds for low thickness dependence; in absolute κσ Mo is mid-field and below Co, annealed Ru second, within large uncertainties.

### D-02: Ru and barrierless integration

**Claim (verbatim).** "Unlike Cu, both materials are compatible with barrierless integration while exhibiting excellent electromigration resistance [5, 13]." (p. 3; Ru part; Mo in D-03)

**Internal evidence.** The paper's own films were deposited on SiO2 without a liner, which shows deposition, not integration or reliability. No adhesion, diffusion or EM data are reported.

**Literature.** [C-007] studies "a barrierless Ru fill scheme"; [C-008] states "Ru can be barrierless independent of the type of deposition", both abstracts. [C-002] (full text): Ru allows barrierless integration "although a thin adhesion-promoting layer might be necessary" (0.3 nm TiN), and "Both Mo and Ru interconnects exhibit exceptional electromigration performance". [13] is a handbook and was not opened (C-014).

**Alternatives.** None for a literature claim.

**Standard practice.** Integration claims cite studies that address the metal (P-29).

**Strongest reading.** Ru is reported barrierless with respect to diffusion and shows strong EM resistance; a sub-nanometre adhesion liner may be needed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-007; C-008
- **Summary:** Literature (opened: [5] full text, [17,18] abstracts) supports barrierless Ru with EM resistance; a thin adhesion liner may be needed.

### D-03: Mo adhesion

**Claim (verbatim).** "Previous studies further show that Mo adheres well to dielectric materials, including SiO2, low-κ organosilicate glass, and SiCO, without requiring adhesion or barrier layers [17, 18]." (p. 3; Mo part of the sentence in D-02)

**Internal evidence.** Asserted by citation only.

**Literature.** The titles and abstracts of the cited [17] and [18] concern Ru ([C-007] "barrierless Ru fill"; [C-008] "DME Ru semidamascene scheme"); neither abstract mentions Mo, so they do not show the statement (full texts closed). The statement itself is made in [C-002] with the same two references (its refs. 179, 180) plus a different primary source for adhesion: "Mo has emerged as a promising candidate for barrierless integration, eliminating the need for an adhesion layer or diffusion barrier on SiO2, low-κ organosilicate glasses, or SiCO", and "base metals such as Mo exhibit strong adhesion to common dielectrics". An uncited work [C-009] says in its abstract, as background, that Ru and Mo "do not diffuse into SiO2" (diffusion, not adhesion; its findings concern electromigration and confirm feasibility for Ru). The sentence in the paper follows [5], whose citation it reproduces.

**Alternatives.** None.

**Standard practice.** Cite the primary study for the metal in question.

**Strongest reading.** Mo is reported barrierless on these dielectrics in the review [5] (with C-009 for diffusion only); the sources cited at this sentence do not show it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-009; C-007; C-008
- **Summary:** The statement is supported by the review [5]; an uncited Ru/Mo study adds only the diffusion point, and the cited [17,18] concern Ru (a citation fix).

### D-04: Cohesive energy and electromigration

**Check.** The sentence is a heuristic ("suggest"). [C-002] states that the electromigration activation energy scales with cohesive energy and that high-cohesive-energy metals favour barrierless dielectric reliability. Handbook values for melting points [13] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [5] gives the cohesive-energy argument for EM and barrierless reliability; [13] unopened.

### D-05: Co adhesion concern

**Claim (verbatim).** "Although Co exhibits competitive transport performance (Fig. 3c) , its adhesion reliability and resistance to delamination require further investigation [19]." (pp. 3-4)

**Internal evidence.** No adhesion data. Fig. 3c shows Co with the highest κσ at every thickness.

**Literature.** The abstract of [19] [C-010] reports Co interconnects on a 10 nm logic technology with EM time-to-failure "at least four orders of magnitude higher" than Cu and intrinsic TDDB meeting expectations; it does not mention adhesion or delamination (full text closed). [C-002] states that Co is in high-volume manufacturing and needs a barrier because it migrates into low-κ dielectrics; the stated obstacle for Co is barrier/drift, not delamination.

**Alternatives.** The reason to exclude Co is the barrier requirement, which the paper does not state.

**Standard practice.** P-29.

**Strongest reading.** Co shows the best κσ in Fig. 3c, is in production, and needs a barrier; the cited source does not address adhesion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010; C-002
- **Would settle it:** the full text of [19] and an adhesion test of the Co films.
- **Summary:** Co's integration problem is real but is barrier/drift [5]; [19]'s abstract is favourable and silent on delamination.

### D-06: Ru and Mo as the most promising candidates

**Claim (verbatim).** "Within this framework, Ru and Mo emerge as the most promising candidates for future logic and memory interconnects." (p. 4; Abstract "promising candidates")

**Internal evidence.** By the paper's metric (Fig. 3c) Co ranks first, annealed Ru second, Mo third (D-01), and the ranking is not resolved within the uncertainties. The deciding arguments are not measured here: barrierless integration (D-02, D-03: supported by literature), EM (D-04), and Co's adhesion (D-05, weak). Cu with Ta at 27 nm as-deposited is still 2.5-3.8 times above Co and Mo (C-04; 1.1e9 against 4.3e8 and 2.9e8, Phase 7 recomputation). The metric κσ is a product with no stated link to a circuit criterion (E-01); linewidth, aspect ratio, resistivity at narrow lines and via resistance are not considered; films were blanket and 25-100 nm thick, with no data below 20 nm. Defence pass: the paper says "Within this framework" and cites [5], [13], [17], [18], [19] for the integration criteria, and [5] reaches the same conclusion (acknowledged below); the finding stands because the κσ framework itself puts Co first (Fig. 3c, p. 3), so "most promising" is carried by the literature, not by the paper's measurements.

**Literature.** [C-002] concludes "Among the materials studied, Ru and Mo emerge as the most promising candidates", from resistance, reliability and integration criteria. [C-011] and [C-003] support short-λ metals for narrow lines.

**Alternatives.** Co (production metal) and Ir are not excluded by the paper's data.

**Standard practice.** A ranking uses the criteria it names with data for each (P-13, P-14, P-30).

**Strongest reading.** Ru and Mo are credible candidates, as the literature [5] already states; the paper's measurements show they lose little κσ with thickness down to 25-30 nm but do not place them above Co or establish them as the most promising.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-01, D-02, D-03, D-05, E-01
- **Basis:** paper: Figs 3b, 3c; C-002; C-011
- **Would settle it:** line-level resistance, EM and adhesion data for Ru, Mo and Co at the same dimensions.
- **Summary:** Ru, Mo are credible and match the literature's view; the paper's κσ ranking puts Co first and does not measure the integration arguments.

### D-07: Ru and Mo against the other metals

**Claim (verbatim).** "Our results identify Ru and Mo as particularly promising candidates, exhibiting reduced resistivity scaling and enhanced transport efficiency relative to the other metals investigated." (p. 2)

**Internal evidence.** Resistivity is not plotted; only Fig. 3 and Fig. S5. "Enhanced transport efficiency relative to the other metals": Fig. 3c has Co above both Mo and Ru (annealed and as-deposited) at 25-100 nm, and annealed Ru above Mo. The four-point-probe κ_e values of Fig. S5 (∝σ, read ±3 W/m·K) show that at 5 nm Mo retains ≈0.30 (13/43) of its 100 nm value against ≈0.46 for Ir (16/35), ≈0.10 for Co (6/63); at 10 nm Mo ≈0.65, Ir ≈0.60, Co ≈0.54. Mo is not better than Ir at 5 nm. Ru is not in Fig. S5. In the normalized Fig. 2b (read), Ru is at 0.71 (30 nm) against 0.74 (Co), 0.88 (W), 0.94 (Ir) and 1.00 (Mo) at 25-30 nm, so the claim does not hold for Ru on that reading either (defence pass: reading "efficiency" as the normalized ratio does not rescue the claim for both metals).

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Comparative claims match plotted data (P-18, P-14).

**Strongest reading.** Mo and Ru lose less κσ than Cu, and Mo less than Co at 25 nm; they do not exceed all other metals in absolute value (Co is higher) and the σ data do not show Mo ahead of Ir below 25 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. S5
- **Would settle it:** resistivity scaling plotted for all six metals with uncertainties.
- **Summary:** Fig. 3c puts Co above Mo and Ru throughout and Fig. S5 does not show Mo's σ scaling ahead of Ir.

## Group D summary

- Verdicts: 3 Supported (D-02, D-03, D-04), 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: none
