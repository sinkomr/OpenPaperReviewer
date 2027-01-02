# Review of "Solid-State Dealloying Enables Local Symmetry Breaking in Ternary Intermetallic Thin Films"

| | |
|---|---|
| Paper | arXiv:2609.28249v1 |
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

The paper reports that annealing epitaxial LaAgGe films removes Ag and turns them into AlB2-type La–Ag–Ge films that superconduct below 1 K. That conversion and the superconductivity are well supported by X-ray diffraction and resistance data. The local-symmetry-breaking result in the title and abstract is not: the histogram of Ag–Ge offsets is one symmetric peak centred on zero, with no stated position precision and no reference measurement, so it cannot be told apart from scatter about flat layers (I-1). Separately, one plotted in-plane critical-field data set repeats the out-of-plane one, and the in-plane fit does not reproduce the tabulated fields with the formula given; both need correction but overturn no conclusion.

**In plain language.** The authors made a thin crystal by baking some silver out of a starting film, and the new film loses all electrical resistance near absolute zero. They also say that inside it, neighbouring atoms sit slightly above or below one another in a lopsided way. The measurements shown cannot yet distinguish that from ordinary measurement jitter. Some graphs and tables about the magnetic-field behaviour also disagree with each other.

## 2. What the paper establishes

- Annealing LaAgGe films at 800–900 °C gives films whose average structure is AlB2-type, with Ag loss (A-01). The sequence with composition is clear: LaAgGe, a mixture, single-phase AlB2-type for the sampled Ag/La 0.20–0.43, then a mixture with LaGe2 (A-03, A-04, A-05, A-08). No second phase appears across the thickness series (A-11).
- The converted films superconduct below 1 K, with Tc differing between films and a maximum near 0.96 K at Ag/La 0.27, while the parent LaAgGe film does not (D-01, D-02, D-03). The parent film is a good control, and each composition film was measured by XRD, EDS and transport on the same piece.
- In-plane critical fields exceed out-of-plane ones (D-11), and across composition the in-plane Pauli ratios of 1.8 to 5.0 recompute from the table under the stated 50 % criterion (D-09).
- The microscopy resolves the film (B-05) and shows local patches with and without the parent's doubled c-axis period (B-04).
- Normal-state trends are in the data (C-01, C-02, C-04, C-05). The paper states the single-band limits and says it does not identify the cause of the large critical fields.

## 3. Main problems

### 3.1 Critical

#### I-1: Local Ag–Ge displacements are not separated from measurement scatter (B-01, B-03)

Fig. 2d is a single symmetric peak at zero with a standard deviation of about 16 pm, from one field of one film, and little weight at the ±39 pm parent values. The paper gives no position precision, no reference region of known zero offset and no pair count. The sign of each offset also depends on calling the brighter column of a pair Ag-rich. Only about 10 to 17 % of honeycomb sites hold Ag at Ag/La ≈ 0.20 (calculation), and no intensity test of the labels is shown. A flat lattice measured with noise would give the same histogram. This does not show the layers are flat. It shows that the data presented cannot decide. Running the same fitting on a planar reference or noise-matched simulation, and on the as-grown film, would settle it.

### 3.2 Major

#### I-2: The title's symmetry breaking rests on patches of undetermined origin (B-02)

The local Fourier transforms (Fig. S6) do show doubled-c contrast in parts of the converted film, so a local departure from the single-layer cell is seen. Those patches could be LaAgGe that did not fully convert, or chemical ordering without buckling. Neither was tested, and only one film was imaged.

#### I-3: The as-grown series does not show that annealing is needed rather than Ag loss (A-02)

No Ag/La is reported for the as-grown films. Read from Fig. S1b, the most Ag-poor single-phase one has c ≈ 4.02 Å, the same as the LaAgGe component of the annealed two-phase film at Ag/La 0.47. So these films are not shown to have reached the 0.20–0.43 window where annealed films are AlB2-type.

#### I-4: "A factor of approximately 6" above the Pauli estimate is one film at one criterion (D-10)

Only the 7.3 nm film reaches this; the 10.2 nm film gives 2.9. Its transition spans about 118 to 288 mK between the 10 % and 90 % points. The measured 50 % field near 20 mK is about 1.6 T (ratio about 5.5), below the 1.90 T extrapolation. Estimates from Fig. S9 give about 3.7 with the 90 % criterion and 6.8 with 10 %. The field does exceed the weak-coupling estimate under each.

#### I-5: Metastability is asserted, not tested (E-01)

A route from LaAgGe to an AlB2-type film is shown. Nothing tests that the product is metastable. In the La–Au–Ge analogue the AlB2-type phase comes from arc melting and survives annealing at 850 °C [C-001].

#### I-6: Control of local structure is not demonstrated (E-02)

Annealing changes the average structure and composition. Local structure was imaged at one composition, and the paper itself says its composition dependence and any link to electronic properties are not determined.

## 4. Minor and cosmetic points

- **The 29 nm in-plane data in Fig. 5f are the out-of-plane data (D-08).** The 29.0 nm points and fit in Fig. 5f match those in Fig. 5e point for point (about 3 mK and 0.02 T after an axis shift), with a zero-temperature intercept near 0.66 T. Table S3 and Fig. 5h use 1.53 T for this film, which no plotted data show. The panel needs replotting; the trend over the three thinner films does not depend on it.

![Fig. 5e and 5f of the paper](figures/fig5ef.png)

*Compare the orange 29.0 nm points in the upper (out-of-plane) and lower (in-plane) panels. From Fig. 5 of M. Ohno et al., arXiv:2609.28249v1; cropped to panels e and f, otherwise unchanged.*

- **The stated in-plane fit does not give the tabulated fields (D-05).** The fixed-thickness formula (Eq. S2) has no free amplitude once ξ and d are set. With the paper's values it predicts 5.0 T for the 7.3 nm film against the listed 1.90 T, and 1.26 to 1.94 times the listed values for the others. The plotted curves were evidently fitted with something left free; the text should say what. The supplement calls this expression a phenomenological parameterization, and no conclusion uses its prefactor.
- **Composition cannot be compared with the bulk window (A-09).** Ge content is never reported. With both honeycomb sites filled, Ag/La 0.20–0.43 corresponds to x = 0.10–0.215, outside the bulk window x ≈ 0.25–0.375 that the paper calls consistent. With Ge/La = 1 and vacancies it would be 0.17–0.30. The source [C-001] is a La–Au–Ge study that sampled x in steps of 0.125.
- LaCuGe lies about 0.3 Å below the a–c trend it is said to follow (A-06).
- Table S2's 7.3 nm conductivity, mobility and mean free path are about twice what the plotted resistance gives (C-03).
- The 5.3 nm critical thickness is not determined: 1/R is not linear in thickness, and reasonable fits give about 4.8 to 8.5 nm (C-06).
- The same film's in-plane ξ is about 235 nm in Fig. 4g and 46 nm in Fig. 5g; in-plane ξ is never defined (D-06).
- Table S3 rows for 7.3 and 29 nm disagree with Fig. 5e and g (D-07).
- ξ exceeds the thickness only marginally for the two highest-Tc films, so "two-dimensional" is weak for them (D-04).
- The Pauli ratio also rises with thinning for perpendicular fields (0.46 to 1.14), so part of the thickness trend is not orbital (D-12).
- The quoted Ag/La uncertainty of ±0.02–0.03 is not backed by standards (A-10).
- φ-scans are shown for one film of each structure, not across the series (A-07).
- The cited bulk window is a pair of sampled compositions, not measured limits (A-12).
- Per-film compositions and recipes for the two series are not tabulated (E-03).
- Table S1 lists RRR 1.08 for the Ag/La = 0.06 film; Fig. 3a, b show about 1.36.

## 6. References

Three references were read in full as open manuscripts. The La–Au–Ge study supports the bulk window only in part (A-09, A-12). A paper on picometre-precision microscopy [C-005], read as an abstract, is cited only as an example that position precision can be measured. The thickness-series study of another superconductor supports the orbital-depairing argument and also shows the ratio changing with the Tc definition. The epitaxial LaAuGe/LaPtSb study supports its use (A-13). Reference [29] carries an erratum, which was not read.

## 7. Methods

- Growth and composition: each film measured on one piece; no Ge content and no EDS standards.
- XRD: sound for phase sequence and registry; no uncertainties on lattice parameters.
- STEM: the fit is described; no precision, reference, pair count or test of species labels.
- Critical fields: criterion stated and 10/50/90 % data shown for one film; fit parameters do not match the stated formula.
- Consistency: several figure and table values disagree (section 4).
- Controls: the parent film is a good control; no replicates, and no low-temperature data for the LaGe2-containing film.
- Data and code: no availability statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** The displacement pipeline applied to a planar reference or noise-matched simulation and to the as-grown film, with pair counts and a test of the Ag/Ge labels.
2. Mapping of the doubled-c patches in more than one field and lamella.
3. Corrected Fig. 5f with the 29 nm in-plane R(T, H) curves, and the actual in-plane fit function and parameters.
4. La:Ag:Ge composition against standards (RBS or WDS).
5. Pauli ratios under 10, 50 and 90 % criteria, with a second film near 7 nm.
6. Ag/La of the as-grown series, and direct growth inside the AlB2 window.
7. A stability test or energy calculation for the AlB2-type phase.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: annealing converts LaAgGe to AlB2-type with Ag loss | established |
| B-01: STEM reveals local Ag–Ge displacements of both signs | not established |
| B-02: dealloying enables local symmetry breaking (title) | established in part |
| D-01: converted films superconduct, parent does not | established |
| D-02: composition-dependent superconductivity below 1 K | established |
| D-10: Pauli estimate exceeded about 6-fold in the thinnest films | established in part |
| E-01: a route to metastable phases | established in part |
| E-02: control over atomic-scale configurations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Conversion of LaAgGe to an AlB2-type film | 2 | Supported | none | Medium |
| A-02 | Annealing, not Ag deficiency, gives the AlB2 type | 2 | Unsupported | Major | Medium |
| A-03 | Single-phase window 0.20–0.43 | 2 | Supported | none | High |
| A-04 | Out-of-plane repeat versus composition | 1 | Supported | none | High |
| A-05 | a contracts and c expands | 1 | Supported | none | High |
| A-06 | Common a–c trend line including LaCuGe | 1 | Contradicted | Minor | High |
| A-07 | Single epitaxial registry across the series | 1 | Partially Supported | Minor | High |
| A-08 | Bounded homogeneity range | 2 | Supported | none | High |
| A-09 | Agreement with the bulk La–Au–Ge window | 2 | Unsupported | Minor | High |
| A-10 | EDS uncertainty of ±0.02–0.03 | 2 | Unsupported | Minor | Medium |
| A-11 | No phase separation across the thickness series | 1 | Supported | none | Medium |
| A-12 | Cited bulk window x ≈ 0.27–0.375 | 1 | Partially Supported | Minor | High |
| A-13 | Cited epitaxial LaAuGe and LaPtSb | 1 | Supported | none | High |
| B-01 | Local Ag–Ge displacements of both signs | 3 | Unsupported | Critical | Medium |
| B-02 | Title: dealloying enables local symmetry breaking | 3 | Partially Supported | Major | Low |
| B-03 | Columns assigned Ag-rich or Ge-rich by brightness | 2 | Unsupported | Major | Medium |
| B-04 | Local FFTs with and without doubled c | 2 | Supported | none | Medium |
| B-05 | Continuous film and resolved interface | 1 | Supported | none | High |
| C-01 | RRR near unity | 1 | Supported | none | High |
| C-02 | Mean free paths 0.16–0.26 nm | 1 | Supported | none | Medium |
| C-03 | Thickness-series mean free path and Table S2 | 1 | Partially Supported | Minor | High |
| C-04 | RRR and σ largest mid-window | 1 | Supported | none | High |
| C-05 | Hall sign | 1 | Supported | none | High |
| C-06 | Critical thickness of 5.3 nm | 2 | Unsupported | Minor | High |
| D-01 | Superconductivity in converted films, none in LaAgGe | 2 | Supported | none | High |
| D-02 | Composition-dependent Tc below 1 K | 2 | Supported | none | Medium |
| D-03 | Tc peaks near 1 K at 0.27 | 1 | Supported | none | High |
| D-04 | Coherence length exceeds thickness, so two-dimensional | 2 | Partially Supported | Minor | Medium |
| D-05 | In-plane fit with fixed thickness (Eq. S2) | 1 | Contradicted | Minor | High |
| D-06 | In-plane coherence length in Figs. 4g and 5g | 1 | Contradicted | Minor | High |
| D-07 | Table S3 versus Fig. 5 | 1 | Contradicted | Minor | High |
| D-08 | Fig. 5f, in-plane Hc2 of the 29.0 nm film | 1 | Contradicted | Minor | High |
| D-09 | Pauli ratios across composition | 2 | Supported | none | Medium |
| D-10 | Pauli-field estimate exceeded by about 6 | 2 | Partially Supported | Major | High |
| D-11 | Anisotropic and composition-dependent Hc2 | 1 | Supported | none | High |
| D-12 | Ratio rises as films thin, consistent with less orbital depairing | 2 | Partially Supported | Minor | Medium |
| E-01 | A route to metastable phases | 2 | Partially Supported | Major | Medium |
| E-02 | Control over atomic-scale configurations | 3 | Partially Supported | Major | High |
| E-03 | Composition and thickness as independent controls | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Peterson et al., J. Am. Chem. Soc. 145, 21612 (2023) | full_text | confirmed |
| C-002 | Dorrian et al., Phys. Rev. Lett. 137, 066002 (2026) | full_text | confirmed |
| C-003 | Du et al., APL Mater. 7, 121107 (2019) | full_text | confirmed |
| C-004 | Newbury and Ritchie, Scanning 35, 141 (2013) | abstract | confirmed |
| C-005 | Yankovich et al., Nat. Commun. 5, 4155 (2014) | abstract | confirmed |
| C-006 | Wu et al., Nat. Commun. 8, 1919 (2017) | abstract | confirmed |
| C-007 | Tinkham, Phys. Rev. 129, 2413 (1963) | abstract | confirmed |
| C-008 | Świątek et al., J. Alloys Compd. 971, 172712 (2024) | abstract | confirmed |
| C-009 | Clogston, Phys. Rev. Lett. 9, 266 (1962) | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data, STEM images and code are not available, so offsets could not be refitted.
- Values read from plots carry the reading uncertainties given in `00_extraction.md`; the 10 % and 90 % criterion ratios are approximate.
- References [33], [20] and [34] were read as manuscripts, not published versions.
- The STEM precision paper [C-005] was read as an abstract only; that a measured noise floor is needed here (checklist item P-11) is the reviewer's judgement.
- The record for reference [39] was not confirmed, so the bulk LaAgGe lattice comparison was not checked. Reference [40] was not confirmed either.
- Tinkham's expression was checked only against an abstract; the arithmetic on the in-plane fit (D-05, section 4) uses the formula as the paper prints it.
