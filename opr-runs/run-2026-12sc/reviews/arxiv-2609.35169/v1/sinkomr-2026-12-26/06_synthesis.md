# Review of "Improving the critical current density of the V0.59Ti0.40Ce0.01 alloy superconductor through successive cold-working and annealing at different temperatures"

| | |
|---|---|
| Paper | arXiv:2609.35169, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetisation measurements on a V–Ti–Ce alloy cold-rolled and annealed at 550 °C, compares them with earlier 450 and 650 °C series, and concludes that 550 °C is the best route. The large rise in critical current density (Jc) after the first 550 °C anneal is well shown. The ranking of 550 °C first is not: the as-cast curve used to normalise the 550 °C series in Fig. 8 is 3–4 times lower than the as-cast curve in Fig. 5, and with the Fig. 5 curve 550 °C no longer gives the largest enhancement at 0, 2 or 5 T. The two-mechanism pinning curves in Fig. 6 also do not add up to the sample they are shown for, and no microscopy supports the defect assignments.

**In plain language.** Rolling and heating this metal does let it carry much more current in a magnetic field. The paper's claim that 550 °C is the best heating temperature depends on a starting value that the paper itself shows in two different ways. Its explanations of why the material improves are suggestions that were not directly observed.

## 2. What the paper establishes

- The processing route (A-01) and a predominantly β-phase alloy with cubic cerium oxide (A-04, A-05).
- The first anneal raises Jc by about an order of magnitude at several tesla, visible directly in the raw loops (C-04). Jc then falls much less steeply with field than in the as-cast state (C-06), and the third cold-rolled sample still carries a resolvable Jc near 8.5 T (C-07).
- All three series improve strongly on processing (F-06). 650 °C gives the highest zero-field Jc (E-03) and 450 °C the best high-field Jc (E-04).
- The resistivity sequence (B-03), the two-humped pinning-force curves (D-02), a high-field curve at the Δκ position (D-04), and a standard Bean analysis (C-09).

Done well: synchrotron XRD at every step, full hysteresis loops shown, and a within-series sequence of retained pieces.

## 3. Main problems

### 3.1 Critical

#### I-1: The ranking of 550 °C rests on an as-cast reference that conflicts with Fig. 5 (F-02, F-05, E-10)

Fig. 8 plots Jc divided by the as-cast Jc of each series. Dividing the Ann3 Jc of Fig. 5 by the Fig. 8 ratio gives the as-cast value that Fig. 8 must have used:

| Field | As-cast Jc in Fig. 5 (A/m²) | Implied by Fig. 8 (A/m²) | Factor |
|---|---|---|---|
| 1 T | 5.2e7 | 1.45e7 | 3.6 |
| 2 T | 2.5e7 | 7.5e6 | 3.4 |
| 5 T | 3.2e6 | 8.6e5 | 3.8 |

Reading uncertainty is about 15 % on each value. Fig. 7 uses the lower values (using its Ann3 points instead gives factors of about 3.0 to 3.4 at 2 and 5 T), and at zero field plots about 2e8 where the text and Fig. 5 give 4.35e8. With the Fig. 5 curve, the 550 °C enhancement (Ann3 and CW3) is about 13–17 at 2 T, against 18 (450 °C CW3) and 22 (650 °C CW2); at 5 T it is 35–52 against 65 (450 °C CW3); at zero field 5.3 against about 11 (650 °C CW2). Even as plotted, the lead does not hold over the whole range: at 7 T the 550 °C CW3 point lies below 450 °C. The paper does not give the dimensions needed to decide which curve is right, and the Fig. 4 loops cannot settle it without them. Fig. 5 is the version that agrees with the text and with the other two series' as-cast values. If Figs. 7–8 are right, then Fig. 5 and the quoted 4.35e8 are wrong and the ratio result would survive. As published, the conclusion that 550 °C is the most effective or optimum route (F-02, F-05) cannot stand, and the explanation offered for unequal starting values (E-10) has an uncertain premise.

On an absolute scale 550 °C is highest at neither zero field nor 5–6 T.

### 3.2 Major

#### I-2: Pinning curves do not decompose the data, and the defect assignment is not observed (D-05, D-06, D-07)

In Fig. 6 the two drawn curves sum to 68 % of the Ann1 data at 1.3 T and 66 % at 4.25 T (±5 %). No total fit, amplitudes or exponents are given, and no curves are shown for other samples. Separately, the Ann1 Jc implied at 5 K (Fp/μ0H: 3.6e8 at 2 T, 1.55e8 at 4 T) is 1.1–1.4 times its 4 K value in Fig. 5; Jc should fall on warming. The data support a low-field and a high-field contribution, not the specific assignment to grain boundaries, dislocations and β–α′ interfaces for all samples. Fits that reproduce the data, plus microscopy, would resolve it.

#### I-3: Microstructural causes are asserted without measurement (C-08, E-02, E-09)

No dislocation density, grain size, precipitate size or location is measured. The abstract of the cited 650 °C study says α phase is detrimental to Jc; this paper invokes α on grain boundaries as helping, and the full text of that study was not available to reconcile them.

#### I-4: Later cycles are not marginal at high field (C-05)

At 5 T the 550 °C states from Ann1 onward differ by up to a factor of 2 and at 7 T by 2.7; of the two measured beyond 7 T, Ann3 reaches about 7.9 T and CW3 8.5 T. The statement holds up to a few tesla.

#### I-5: Tc does not rise step by step (B-01)

Fig. 3 shows a net rise of about 0.12 K, with falls from Ann1 to Ann2 and from CW3 to Ann3.

#### I-6: Comparisons stated more strongly than the plotted values allow (E-06, F-01, F-03)

The statement that up to 5 T annealed samples are comparable to or slightly higher than the preceding cold-worked ones is contradicted: Ann1 is many times CW1, and 650 °C Ann2 is about a third of CW2 at 2 T (E-06). "Most balanced" has no criterion; by Jc(7 T)/Jc(0), 450 °C is flattest (F-01). The first 550 °C anneal is comparable to a third-cycle 450 °C sample only at 7 T and only against Ann3; CW3 is five times higher (F-03).

## 4. Minor and cosmetic points

- Fig. 6 grain-boundary curve peaks at h ≈ 0.21, not the stated 0.33, which is the point-pinning value (D-03).
- The marked Ce peak near 25.6° matches no fcc Ce reflection (A-03); α markers are missing from early patterns and do not sit at α-Ti positions (A-02).
- Legends of Fig. 7(c),(d) swap the 450 and 650 °C colours (methods Topic 5).
- As-cast Jc is quoted as 4.35e8 while Fig. 7 plots about 2e8 (C-01); 1.6e4 A/m² at 7 T is far below the visible resolution (C-02).
- High Jc "above 7 T" is stated for the first 550 °C anneal, which was measured only to 7 T; CW3 and Ann3 do carry Jc above 7 T (F-04).
- CW1 is 1.2–2 times the as-cast Jc (C-03); the 6.5 T statement holds for CW2 and CW3 only (D-08).
- 7 T values of annealed samples are not comparable at 650 °C (E-07); CW3 Jc is not inversely proportional to temperature (E-08).
- α′ volume fraction is not measured (B-02); α difference between series and precipitate sizes cannot be judged here (E-01, E-05); H_irr rests on loops not shown (D-01).

## 6. References

[41] (read as arXiv:1912.04507v2) supports its use and gives the pinning table used for D-03. [46] was read only as an abstract, and [45] and [51] could not be read; no verdict of Contradicted or severity of Critical rests on them.

## 7. Methods

One piece per state, no uncertainties, no sample dimensions, no noise floor, no microscopy and no total pinning fit are the main gaps. Synchrotron XRD, full loops and a standard Bean analysis are sound. Data are available on request only.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Raw M(H), thickness and width for all three as-cast pieces and the 550 °C states, and Figs. 5, 7, 8 re-plotted from one data set.
2. Replicate pieces to set the spread in Jc.
3. Total Dew-Hughes fits for each sample with parameters, and a check of the Ann1 4 K and 5 K files.
4. SEM/TEM and XRD refinement: grain size, α location, dislocation density.
5. A stated figure of merit for comparing temperatures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Tc rises gradually | established in part |
| C-04: first anneal raises Jc over the range | established |
| C-05: later cycles change Jc only marginally | established in part |
| C-06: weak field dependence | established |
| C-07: finite Jc to 8.5 T | established |
| D-06: grain boundaries low field, dislocations and β–α′ high field | established in part |
| E-03: 650 °C highest low-field Jc | established |
| E-04: 450 °C best high-field Jc | established |
| F-01: 550 °C most balanced | established in part |
| F-02: 550 °C largest enhancement | contradicted |
| F-03: first anneal comparable to third cycle at 450 °C | established in part |
| F-05: 550 °C optimum and superior overall | not established |
| F-06: processing improves Jc | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Processing route | 1 | Supported | none | Medium |
| A-02 | Phase content | 1 | Partially Supported | Minor | Medium |
| A-03 | Elemental Ce | 1 | Unsupported | Minor | Medium |
| A-04 | β lattice parameter | 1 | Supported | none | Low |
| A-05 | CeOx identification | 1 | Supported | none | Low |
| B-01 | Tc trend | 1 | Partially Supported | Major | High |
| B-02 | Cause of Tc rise | 2 | Unsupported | Minor | Medium |
| B-03 | Residual resistivity | 1 | Supported | none | Medium |
| C-01 | As-cast zero-field Jc | 1 | Partially Supported | Minor | Medium |
| C-02 | As-cast Jc at 7 T | 1 | Unsupported | Minor | Medium |
| C-03 | Effect of first cold rolling | 1 | Partially Supported | Minor | High |
| C-04 | Gain at first anneal | 2 | Supported | none | High |
| C-05 | Later cycles | 2 | Partially Supported | Major | High |
| C-06 | Weak field dependence | 2 | Supported | none | Medium |
| C-07 | Finite Jc to 8.5 T | 2 | Supported | none | Medium |
| C-08 | Cause of CW3 performance | 2 | Unsupported | Major | High |
| C-09 | Bean formula | 1 | Supported | none | High |
| D-01 | Irreversibility field | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | Two maxima | 1 | Supported | none | High |
| D-03 | Low-field peak position | 1 | Contradicted | Minor | High |
| D-04 | High-field peak position | 1 | Supported | none | High |
| D-05 | Two-term decomposition | 2 | Contradicted | Major | High |
| D-06 | Pinning assignment | 2 | Partially Supported | Major | Medium |
| D-07 | Same mechanisms in all samples | 2 | Unsupported | Major | High |
| D-08 | Cold-worked against annealed at 5 K | 1 | Partially Supported | Minor | High |
| E-01 | Phase difference between series | 2 | Cannot Evaluate | Minor | Medium |
| E-02 | α at grain boundaries | 2 | Unsupported | Major | Medium |
| E-03 | Highest low-field Jc | 2 | Supported | none | Medium |
| E-04 | Best high-field Jc | 2 | Supported | none | Medium |
| E-05 | Deterioration at 650 °C | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Annealed against cold-worked | 2 | Contradicted | Major | High |
| E-07 | Annealed samples at 7 T | 1 | Partially Supported | Minor | High |
| E-08 | CW3 against temperature | 1 | Contradicted | Minor | High |
| E-09 | Dislocations and temperature | 2 | Unsupported | Major | High |
| E-10 | As-cast differences | 2 | Unsupported | Major | Medium |
| F-01 | Most balanced | 2 | Partially Supported | Major | Medium |
| F-02 | Largest enhancement | 2 | Contradicted | Critical | Medium |
| F-03 | First anneal against third cycle | 2 | Partially Supported | Major | High |
| F-04 | Above 7 T | 2 | Unsupported | Minor | High |
| F-05 | Optimum balance | 2 | Unsupported | Critical | Medium |
| F-06 | SCA improves Jc | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Paul et al., [41] | full_text | confirmed |
| C-002 | Khandelwal et al., [46] | abstract | corrected |
| C-003 | Ramjan et al., [45] | metadata | unverified |
| C-004 | Dew-Hughes, [51] | metadata | unverified |
| C-005 | Sundar et al., arXiv:1801.05093 | full_text | confirmed |

## Appendix C: Limits of this review

- [45] (450 °C data) and [51] were not read; [46] (650 °C data) only as an abstract. The 450 and 650 °C values are taken as this paper plots them.
- [41] was read as a preprint; D-03 uses its table of pinning functions.
- Values are read from raster figures (typically ±10–15 %); no numerical data were available.
- The α-Ti and Ce lattice constants used for A-02 and A-03 are recalled, not checked against a source.
- No supplementary material exists or was referred to.
