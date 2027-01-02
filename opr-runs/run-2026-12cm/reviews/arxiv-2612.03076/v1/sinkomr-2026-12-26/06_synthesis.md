# Review of "Shear and confinement control bacterial accumulation in narrow ducts"

| | |
|---|---|
| Paper | arXiv:2612.03076, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures motile *E. coli* accumulating in six parallel 12.4 µm-high ducts fed from a reservoir, over four flows, and interprets the data with a two-population (downstream/upstream) exchange model. The measured results largely stand: up to about 14-fold accumulation, more in narrower ducts and slower flow, none for non-motile cells, and a front that travels downstream well below the fluid speed. The quantitative model layer is weaker. The absolute exchange rates and the dispersion values are not reliable as reported, because the figures do not follow from one parameter set: the text gives a = 1.24 µm/s, Fig. 4E is drawn with 1.0 µm/s, and Figs. 4C-D and S7 correspond to about 2 µm/s. The model's agreement with the data also uses inputs taken from each run and is shown at one position only.

**In plain language.** Swimming bacteria pile up inside very narrow channels, to many times the concentration of the liquid feeding them, and the experiment shows this convincingly. The authors also estimate how often bacteria switch between drifting downstream and swimming back upstream. Those estimates are much less certain than presented, and different figures use different numbers.

## 2. What the paper establishes

- Accumulation up to about 14 × C0 at 3.58 mm in the 30 µm duct at the lowest flow (B-01), increasing with confinement and, mainly between the two lowest flows, with slower flow (B-02).
- A clean null: azide-treated cells stay at C/C0 ≈ 1 in all six ducts (B-04), which also supports the normalisation.
- Upstream swimmers at the side edges and near-wall enrichment (A-03, A-04).
- A downstream front slower than the fluid, with a speed matching the mean bacterial velocity within the errors (C-01, C-03), and a nearly constant flux along each duct (C-04).
- Both an elevated flux (2-4.6 × Vave C0) and a slowed net transport contribute (C-05, E-01).
- The model algebra (D-01), the fit of the population ratio (D-02), the finding that a common inlet concentration C0 cannot give the observed values (D-11), and diffusive broadening of the model fronts (F-01).
- Centre velocity and shear rate agree across ducts to 5% (A-01). Running all six ducts in parallel from one reservoir is a good design for comparing widths.

## 3. Main problems

### 3.1 Critical

None. Each headline claim that is narrowed below survives in the narrower form.

### 3.2 Major

#### I-1: The figures do not follow from the quoted rate constant (D-04, F-02, D-03)

The text gives a = (1.24 ± 0.03) µm/s and τDU = 24-160 s. Fig. 4E, the plot of τDU = w/a, runs from 30 to 200 s, which is a = 1.0 µm/s. In the other direction, Eq. (10) evaluated at a = 1.24 µm/s with the measured velocities gives dispersion coefficients about 1.6 times larger than those in Fig. S7 for all six widths, and a direct numerical solution of the model reproduces Figs. 4C-D only near a = 2 µm/s (30 µm duct; Methods, Topic 5). The last two statements assume the model used the measured velocities, as Sec. C says it did; the values used are not listed. The minimum in Fig. S3 is shallow (about 1-1.5% change in the error between a = 1.0 and 1.5), and the ±0.03 has no stated origin.

![Fig. 4E of the paper: a straight line reaching 200 s at 200 µm](figures/fig4E.png)

*What to look at: τDU at 200 µm is 200 s, while the text's w/a gives 160 s. From Fig. 4E of García-Gordillo et al., arXiv:2612.03076v1; cropped and resized.*

Resolution: regenerate Fig. 4 and S7 from one parameter set and tabulate vD, vU, DD, DU and Cin.

#### I-2: The model's agreement is not an independent test of it (D-06, D-07, D-10)

Each run supplies its own inlet value, read at t = 0 at 3.58 mm and not at the inlet, plus its velocities; the steady state then depends only on the ratio r, itself fitted to the measured CU/CD. The inlet position was imaged but not reported. The comparison is shown only at 3.58 mm although transients exist at two further positions. Resolution: report inlet data, overlay the model on the 6.07 and 10.74 mm transients, and predict held-out conditions.

#### I-3: Absolute rates are weakly constrained and rest on assumed forms (D-05, D-08)

The data fix the ratio of the two rates. The forms kDU = a/w and kUD = γ̇b(1 + ℓc/w) are imposed. The supporting simulation gives times of 1-7 s, about 20 times shorter than the fitted ones, for a differently defined quantity. Resolution: long single-cell tracking in one duct, or free per-condition fits and a comparison of alternative rate laws.

#### I-4: The dispersion statement is a model result that was not compared with experiment (F-03)

Exchange rates set Deff within the model (Eq. (10) is correct), but no measured front width is compared with it. A spread of swimming speeds or run times, absent from a two-velocity model, could dominate the real front. Resolution: measure front widths from the three positions.

## 4. Minor and cosmetic points

- "Nearly identical mean fluid velocities" (Sec. B, Conclusions) conflicts with Fig. 3C, 32 to 41 µm/s (C-06, Contradicted, Minor). J/J0 is unaffected.
- The separate dependencies of the two times in Fig. 4E-G follow from the chosen forms (D-09, Unsupported, Minor because the paper calls the forms proposed).
- Fig. 4I is a consistency check, not independent confirmation: the measured flux ratio equals Css × veff/Vave from the paper's own figures to 0.5%, and Eq. (11) states the identity (E-02).
- The initial C/C0 is up to about 4 and varies with position (A-02).
- The abstract's "several minutes to tens of minutes" describes the lowest flow and a half-rise time (C-02).
- The sorting-by-persistence explanation of the axial decline is one of several (E-03).
- Generality beyond one strain, height and medium is untested (G-02).
- Not claims, but to fix: C0 measurement and replicate numbers are unstated; "Vmax < 200 µm/s" (Sec. A) against flows of 202.7 and 265.5 µm/s; three positions in Results against four in Methods; ref. [5] is Biophys. J. 102 (printed 105); ref. [17] is published in J. Fluid Mech. 777, 482 (2015).
- No data or code availability statement; Supporting videos 1 and 2 are not supplied.

## 6. References

Refs. [1] (abstract only), [7] and [35] support their use. Ref. [8] supports it in part: it reports upstream invasion and densification at the channel entrance, not a measured downstream enrichment. None of those opened fills the gap the introduction states (G-01).

## 7. Methods

Sound: the non-motile control, the parallel-duct design, flow measurement with tracers, and the stated steady-state window. Gaps: normalisation and counted depth not described; inlet condition not measured at the inlet; fit identifiability and validation; inconsistent parameters across panels; no replicate count, data or code.

## 8. What would settle the open questions

1. One parameter table, and Figs. 4 and S7 regenerated from it (with item 2, the smallest set for the main problems; there are no Critical findings).
2. The model overlaid, without refitting, on the 6.07 and 10.74 mm data.
3. Inlet-position concentration and flux for all 24 runs.
4. Lagrangian dwell-time measurements in one duct.
5. Measured front width against distance, compared with Eq. (10).
6. The C0 protocol, counted depth and number of independent replicates.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: up to 14 × the reservoir concentration | established |
| B-02: increases with confinement and slower flow | established |
| C-01: slow downstream front | established |
| C-03: front moves at the mean bacterial velocity | established |
| E-01: two contributions, influx and retention | established |
| D-07: model captures dynamics in 24 conditions | established in part |
| D-08: exchange rates inferred | established in part |
| F-03: rates determine front dispersion | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Because the channels share the same height, which is smaller than all… | 1 | Supported | none | High |
| A-02 | To ensure consistency in the initial conditions between different flux… | 1 | Partially Supported | Minor | Medium |
| A-03 | Upstream-swimming bacteria preferentially accumulate near the channel… | 1 | Supported | none | High |
| A-04 | Transverse concentration profiles reveal pronounced near-wall enrichme… | 1 | Supported | none | High |
| B-01 | motile Escherichia coli accumulate to concentrations up to fourteen ti… | 2 | Supported | none | Medium |
| B-02 | Accumulation increases with confinement and decreasing flow velocity. | 1 | Supported | none | High |
| B-03 | without bacterial growth or imposed chemical gradients | 1 | Supported | none | Medium |
| B-04 | Nonmotile bacteria do not show measurable accumulation under comparabl… | 1 | Supported | none | High |
| C-01 | reveal a downstream-propagating concentration front that advances subs… | 2 | Supported | none | High |
| C-02 | with local concentrations taking several minutes to tens of minutes to… | 1 | Partially Supported | Minor | High |
| C-03 | Accumulation develops through a concentration front that advances at t… | 2 | Supported | none | Medium |
| C-04 | The largest decrease between the first and last measurement positions… | 1 | Supported | none | High |
| C-05 | J/J0 differs substantially between channels, reaching approximately 4.… | 2 | Supported | none | Medium |
| C-06 | despite their common reservoir and nearly identical mean fluid velocit… | 1 | Contradicted | Minor | High |
| D-01 | This result explains the accumulation: upstream swimming reduces the n… | 1 | Supported | none | High |
| D-02 | The predicted population ratios agree with the measured CU /CD across… | 2 | Supported | none | High |
| D-03 | yields a = (1.24 ± 0.03) µm/s (Fig. S3) and b = a/A = (1.21 ± 0.03)×10… | 2 | Partially Supported | Major | Medium |
| D-04 | The inferred downstream-to-upstream transition times, τDU = w/a, range… | 2 | Contradicted | Major | High |
| D-05 | The scaling kDU ∝ 1/w is supported by simulations of self-propelled el… | 2 | Partially Supported | Major | Medium |
| D-06 | The model reproduces the measured steady-state concentrations across a… | 2 | Partially Supported | Major | High |
| D-07 | A two-population model captures the internal transport dynamics across… | 2 | Partially Supported | Major | Medium |
| D-08 | This allows us to infer exchange rates inaccessible to conventional sh… | 2 | Partially Supported | Major | Medium |
| D-09 | The inferred transition times show distinct dependencies on confinemen… | 2 | Unsupported | Minor | High |
| D-10 | we used the measured channel-specific inlet concentration Cin in the b… | 2 | Unsupported | Major | High |
| D-11 | Assuming instead a common inlet concentration Cin = C0 substantially u… | 1 | Supported | none | High |
| E-01 | the concentration enhancement arises from two contributions: activity-… | 2 | Supported | none | Medium |
| E-02 | Multiplying the measured J/J0 by the model amplification Vave /vef f c… | 2 | Partially Supported | Minor | Medium |
| E-03 | It suggests a sorting of bacteria by their upstream persistence | 2 | Unsupported | Minor | High |
| F-01 | The fronts broaden diffusively, with Wf2ront ∝ t (Fig. 4D), consistent… | 1 | Supported | none | High |
| F-02 | From the width of the front measured in the two-population model (Fig.… | 2 | Partially Supported | Major | High |
| F-03 | These rates also determine the longitudinal dispersion of the advancin… | 2 | Partially Supported | Major | High |
| G-01 | experiments that follow the development of bacterial accumulation alon… | 2 | Supported | none | Medium |
| G-02 | Our results provide a quantitative framework for understanding microbi… | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Altshuler et al. 2013 (ref. [1]) | abstract | confirmed |
| C-002 | Figueroa-Morales et al. 2015 (ref. [7]) | full_text (preprint) | confirmed |
| C-003 | Figueroa-Morales et al. 2020 (ref. [8]) | full_text (preprint) | confirmed |
| C-004 | Berezhkovskii and Bezrukov 2011 (ref. [35]) | full_text (author manuscript) | confirmed |
| C-005 | Wilkinson et al. 2016 | full_text | corrected |
| C-006 | Munafò et al. 2017 | full_text | corrected |
| C-007 | Kaya and Koser 2012 (ref. [5]) | abstract | confirmed |
| C-008 | Ezhilan and Saintillan 2015 (ref. [17]) | abstract | confirmed |
| C-009 | Palos et al. 2026 (ref. [3]) | abstract (preprint) | confirmed |

C-005 and C-006 are checklist benchmarks behind the data-availability remark; they were cited for more than they say (replicate counts), and the statement was narrowed. No verdict rests on them.

## Appendix C: Limits of this review

- Supporting videos 1 and 2 were not available.
- No raw data or code; values were read from figures, with the uncertainties given in 00_extraction.md.
- The dispersion and rate checks use velocities read from Figs. 3C and S6C and, for the numerical solution, one duct width with zero intrapopulation diffusion.
- Refs. [1], [3], [5], [7], [8], [17], [35] were not read as published full texts. Other references were checked for their record only or not at all (01_checklist_and_references.md). The simulation inputs cited to ref. [36] and [39] were not checked.
- The novelty statement was checked against the cited works and one web search, not a systematic search.
