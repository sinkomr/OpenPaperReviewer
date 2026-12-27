# Review of "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2611.28395, version v2 (26 Nov 2026), with its ancillary Supplemental Material |
| Notices on the paper | none found (arXiv landing page opened 2026-12-15) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified for an ablation test: technique and claim cards removed; seven core cards only) |
| Model | Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines resonant X-ray diffraction (RXD), high-energy powder diffraction and resonant XPCS on Sr2IrO4 to claim a two-stage magnetic ordering (in-plane at about 240 K, 3D at about 225 K), structural distortions that scale as M² and inherit 2D XY critical behaviour, multiscale compressed-exponential magnetic dynamics with critical slowing down, and a magnetostructural mechanism for those dynamics. The measurements themselves hold: a two-component (1 2 0) reflection, a structural anomaly at the magnetic transition, two relaxation timescales and compressed exponents. The interpretive layer does not: the 2D/3D labels are never tested by an L-scan or spatial map, the exponent assignments do not discriminate between classes, the structural values plotted conflict with the paper's own refinement table, the (3 2 4̄) "complete decorrelation" is contradicted by the printed g2 values, and no measurement links the lattice to the dynamics. The single most important reason: the two (1 2 0) components could equally be two regions of the crystal, and nothing in the paper excludes that.

**In plain language.** The authors measured how magnetic order and the crystal's atomic arrangement change as Sr2IrO4 is cooled, and how fast tiny magnetic regions rearrange. They see real effects: the crystal distorts when magnetism appears, and the magnetic regions rearrange slowly on two timescales. But the bigger story, that magnetism appears in two steps, that the lattice follows a particular kind of two-dimensional behaviour, and that the lattice is what drives the slow magnetic rearrangements, is not shown by the data presented. Several numbers in the figures also disagree with the paper's own supplementary tables.

## 2. What the paper establishes

- **Samples and resonance.** Flux-grown crystals in the accepted I41/acd structure (A-01, A-02); the RXD signal is resonant magnetic scattering whose intensity tracks M² (A-03). Energy scans and raw rocking curves at all temperatures are shown in the SM, which made the checks in this review possible.
- **Two magnetic components in (1 2 0).** The rocking curve has two angularly offset components (B-01), one vanishing near 225 K and one surviving to about 240–244 K (B-02); the persisting one has a temperature-independent width (B-10). What they are is open (Section 3.1.1).
- **Structure at the transition.** Lattice parameters evolve smoothly (C-01) and the c axis shows an anomaly over 200–240 K (C-02): there is static magnetoelastic coupling near TN. The rotation also grows below about 245 K in the refinement used for Fig. 3, though its absolute scale is in doubt (C-03, Section 3.2.1).
- **Dynamics.** At 100 K the (1 2 0) speckle decorrelates on two timescales (D-01), with a fast fraction that grows across the three ROIs (D-03); relaxation is compressed (D-05, D-10; mean γ recomputed as 1.81, D-11), as in other antiferromagnets (E-01, E-06); the (3 2 4̄) speckle is static at 170–190 K (D-06) and the relaxation time of its decaying part rises between 200 and 220 K (D-08). The SM prints raw g2 curves and fit parameters, which is what allowed the static fraction to be computed (D-07).
- **Framework and scope.** Eq. (4) correctly shows that spin–lattice coupling creates cross-correlations (E-03); the combination of techniques spans the stated scales (F-04).

## 3. Main problems

### 3.1 Critical

#### 3.1.1 Two-stage ordering (B-08, with A-04, B-04)

**What is claimed.** In-plane long-range order below TN ≈ 240 K and bulk 3D order below T3D ≈ 225 K (Introduction; Sec. IV.A.1).

**What is wrong.** The only evidence is the two-component (1 2 0) rocking curve. No L-scan through (1 2 0), polarization analysis or spatial map is shown, so the 2D character of the persisting component is assumed (A-04). Both components are sharp Bragg peaks offset by about 0.09° and coexist down to 110 K with a fixed width (Fig. 1(g), Fig. 2(b), SM Fig. 4(a)), which is what two slightly misoriented regions with different TN would give; reported TN values of Sr2IrO4 crystals range from about 226 to 240 K [C-001, C-002, C-014]. The paper itself mentions tilted domains and defects (p. 4), and the cited Vale et al. attribute a similar extra component to defects [C-002]. Eq. (3) is fitted to the total intensity, so the 2D/3D split is an output of the assumed model (B-04).

**What would resolve it.** L-scans of both components; beam-position maps of both; a second crystal with its magnetization measured.

#### 3.1.2 Critical slowing down (D-09, with D-07)

**What is claimed.** "Signatures of critical slowing down near the magnetic transition" (abstract; p. 8).

**What is wrong.** Four relaxation times over 200–220 K, no fit to a dynamic scaling form, no data within 5 K of T3D, and none above it. Over the same range the decaying fraction rises from about 9 % to 72 % and the contrast falls about tenfold (SM Fig. 9), so the quantity being timed changes; τ is also non-monotonic (static at 190 K, short at 200 K, longer at 220 K). The paper itself describes these as domain-configuration lifetimes (p. 6), not order-parameter fluctuations.

**What would resolve it.** τ at closely spaced temperatures on both sides of T3D, with a constant illuminated region and static fractions reported, fitted to τ ∝ |T − T3D|^(−zν).

#### 3.1.3 Magnetostructural mechanism driving the dynamics (F-01, F-02, E-10, with E-09)

**What is claimed.** Magneto-structural criticality "driving" the dynamics (title); local distortions locked to the canting and "dynamically imprinting critical magnetic fluctuations onto the lattice" (Sec. VI); SOC and local distortions as the mechanism (abstract).

**What is wrong.** XPCS was done on magnetic reflections only; no structural reflection's dynamics, no strain or sample-to-sample variation of distortion, and no local-structure (PDF) analysis is presented (A-05, E-09, E-10). The canting is not measured, so locking is taken from the literature [C-007] (F-02). The static magnetostructural criticality itself rests on assumed M² coupling and on structural data with the problems of Section 3.2 (C-03, C-07, C-09). The paper's own text is more cautious ("highly suggestive rather than definitive", p. 8).

**What would resolve it.** Simultaneous XPCS of a structural superlattice reflection and a magnetic reflection; dynamics measured under uniaxial strain or on samples with different distortion.

### 3.2 Major

#### 3.2.1 Structural values in Fig. 3 conflict with SM Table I (C-03, C-06)

From SM Table I (O1 x and a), the octahedral rotation is 10.78° at 15 K and 10.57° at 200 K and d(Ir–O1) is 1.973–1.974 Å; Fig. 3 shows about 8.9° and 1.9645 Å at 200 K. The accepted rotation is 11.8(1)° [C-007]. The refinement has GOF 61.8–66.4 and a negative Sr Uiso at 15 K, and no esd's are plotted. The rotation exponent β = 0.186 ± 0.022 (C-06) is therefore fitted to data whose scale and uncertainty are unknown, over reduced temperatures up to about 0.38. Resolution: one stated refinement model with esd's, reconciled with SM Table I, ideally with neutron data for oxygen.

#### 3.2.2 Quadratic scaling and inherited 2D XY behaviour (C-07, C-08, B-07)

The M² relation is assumed in the fit form (TN − T)^(2β), not measured; no plot of distortion against magnetic intensity is shown. The rotation exponent matches the minority (1 2 0) component (β1 = 0.25 ± 0.06, 1.0σ) but not the dominant 3D order (β = 0.334 ± 0.007, 6.4σ, vanishing 16–18 K below the structural onset), and the structural data come from a different specimen whose TN was not measured (C-07). β1 is 0.3σ from the 2D XY effective exponent 0.23 [C-003] but only 1.6σ from 3D XY [C-004]; the paper quotes 0.26 for 2D XY and cites Kosterlitz [C-006], whose abstract states the 2D XY magnetization is zero (B-07). The lattice is assigned to 2D XYh4 and the magnetism to 2D XY, two different classes (C-08). Resolution: Δθ against magnetic intensity on one specimen; exponents with uncertainties that separate the classes.

#### 3.2.3 c-axis strain (C-09, contradicted)

Fig. 3(c) plots "Δ dc/dT (Å/K)" with values 0.83–1.33, which cannot be a slope in Å/K and is not Δc_mag; its inset shows c below the linear baseline from well above TN, contradicting "develops near TN". If a derivative was fitted, the exponent of Δc would be 2β + 1, not 2β. Resolution: Δc_mag with a physical baseline, plotted with units and fitted directly.

#### 3.2.4 Exponent fitting (B-03, A-04, B-04)

Fits extend to reduced temperature about 0.56, with seven free parameters, no data error bars, and T3D = 225 ± 0.03 K from data spaced several kelvin apart; standard practice fits 10⁻³ to 10⁻¹ with ±0.01 K precision [C-002]. TN appears as 240, 240.4, 243, 243.3 and 244 K across the paper. Resolution: critical-region fits, stated temperature steps, χ² against TN, and exponents versus fit range.

#### 3.2.5 XPCS normalization and window (D-07, D-02)

At 200 K only about 9 % of the (3 2 4̄) correlation decays within 1800 s (SM Fig. 9(d): g2(1) = 1.093574, g2(∞) = 1.084712), rising to 72 % at 220 K; Fig. 4(h) renormalizes every curve to run from 1 to 0, which presents this as "complete decorrelation" (contradicted). For (1 2 0) at 100 K, τ_slow up to about 3000 s exceeds the 1800 s window and depends on fixing g∞ = 1 (D-02). The speckle size (about 3.3 µm) is far below the 75 µm pixel and the contrast is 0.003–0.012 (Methods Topic 5). Resolution: ISFs as (g2 − 1)/β with g∞ fitted or bounded, static fractions tabulated, τ_slow as a lower bound where the decay is incomplete.

#### 3.2.6 Assignment of the two dynamical channels (D-04)

The slow channel is labelled 3D and the fast 2D XY-like because the fast fraction follows the Pk1 weight across three contiguous ROIs at one temperature. The labels inherit the open question of Section 3.1.1, and the paper calls the assignment "highly suggestive rather than definitive" (p. 8). Resolution: XPCS of Pk1 alone between 225 and 244 K, where Pk2 is absent.

## 4. Minor and cosmetic points

- (3 2 4̄) β = 0.334 is 1.1σ from Ising and 2.1σ from 3D XY, so it does not single out 3D XY (B-05); β2 = 0.36 ± 0.08 cannot confirm 3D over 2D (B-06).
- The crossover T2D−3D ≈ 210 K (B-09), ν ≈ 0.69 from rocking widths (B-11) and the interlayer-coupling reading of the Pk2 correlation length (B-12) are not supported by the data shown; Fig. 2(b) plots Pk2 widths to about 237 K although Pk2 vanishes near 225 K.
- The α(Ir–O1) minimum lies between 235 and 245 K (C-04); the 210 K dip is one point within the scatter (C-05); c ∝ M² is not shown (C-10); the canting-boundary placement depends on which rotation value is used (C-11).
- "Total scattering on single crystals" is powder diffraction of ground crystals, analysed only by Rietveld (A-05).
- (3 2 4̄) and (1 2 0) dynamics are compared at temperatures 100–120 K apart (D-12); γ > 1 is consistent with, not proof of, collective dynamics (E-02); Eq. (4) makes no prediction for the measured ISFs (E-04) and the uncoupled limit does not force γ = 1 (E-05); the RIXS comparison is to a regime about 13 orders of magnitude faster (E-07); the single (3 2 4̄) channel is imposed by the fit (E-08).
- Novelty of domain-boundary dynamics in this class could not be assessed without a literature search (F-03).
- Reference [62] (Falcão et al., PRE 66, 011405) and [63] (El Shawish et al., PRL 121, 177601) could not be found as cited; [63]'s identifier is that of [49].
- [13] and [40] are the same paper; [32] concerns Sr3Ir2O7, not Sr2IrO4; [36] and [43] carry publisher corrections.
- SM Fig. 9 caption: "as in Fig. ??"; "SM Fig. S6" and "Supplementary Fig. 6" for the same figure; 210 K is labelled T3D in one caption while T3D is 225–227 K elsewhere.
- Uncited relevant work: Boseggia et al. 2013 [C-007], Taroni et al. 2008 [C-003], Pelissetto and Vicari 2002 [C-004].
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Ten references were read in depth (04_references/). Supporting their use: Shpyrko et al. 2007 [48] (two-timescale compressed AFM domain relaxation; full text), Chen et al. 2013 [47] (compressed exponents and jamming; abstract), Cipelletti et al. 2000 [59] (μ ≈ 1.5 in stressed networks; abstract). Supporting in part: Fujiyama et al. 2012 [24] (2D correlations above a single 3D TN, but Heisenberg-like, no 2D XY β), Vale et al. 2015 [25] (XYh4 relevance and a defect-related component, but a single TN and β = 0.195 for 3D order, no 2D/3D decomposition), Abeykoon et al. 2013 [37] (deviation from a high-temperature reference, but not a linear baseline), Dean et al. 2016 [50] (faster 2D recovery, but in a non-equilibrium picosecond regime). Not supporting: Kosterlitz 1974 [33], cited for β ≈ 0.26, states the 2D XY magnetization is zero. Could not access in a form that settles the use: Zafar et al. 2026 [38] and Crawford et al. 1994 [39] (abstracts only; full texts blocked). Record checks: 57 of 59 identifiers matched; [62] and [63] did not.

## 7. Methods

Eight topics (05_methods.md). Sound: resonance energy scans, raw rocking curves and raw g2 curves with fit parameters in the SM, a stated equilibration time, a static (3 2 4̄) control at 170–190 K, stated ROI choices, and lattice parameters from high-energy powder diffraction. Gaps: no L-scans or spatial maps for the 2D/3D decomposition (Topic 1); exponent fits far outside the critical region with uncertainties of unstated origin (Topic 2); Rietveld oxygen parameters poorly determined and inconsistent with the figures (Topic 3); a linear baseline and an apparently normalized derivative for the c-axis strain (Topic 4); unresolved speckle and very low contrast (Topic 5); normalization that hides static fractions and slow times beyond the window (Topic 6); one crystal and a separate powder with no common TN (Topic 7); no data or code (Topic 8).

## 8. What would settle the open questions

Most decisive first; the items marked * are the smallest set that would resolve the Critical findings.

1. * L-scans and beam-position maps of both (1 2 0) components, and magnetization of the crystal and the powder (3.1.1, 3.2.2).
2. * XPCS at closely spaced temperatures through T3D, with static fractions and a dynamic scaling fit (3.1.2).
3. * XPCS of a structural superlattice reflection alongside a magnetic one, or XPCS under strain or across samples with different distortion (3.1.3).
4. A single Rietveld model with esd's reconciled with SM Table I, preferably with neutron data (3.2.1).
5. Δθ and Δc_mag plotted against magnetic intensity on one specimen, with a physical baseline (3.2.2, 3.2.3).
6. Critical-region exponent fits with error bars, χ² against TN and fit-range dependence (3.2.4).
7. ISFs without renormalization, g∞ fitted or bounded, and the binning, beam size and contrast stated (3.2.5).
8. Deposit of raw and reduced data, refinement inputs and analysis scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-08: two-stage ordering, in-plane at 240 K and 3D at 225 K | not established |
| B-07: β1 ≈ 0.25 is close to 2D XY | established in part |
| C-07: structural distortions scale as M² | established in part |
| C-08: lattice inherits 2D XY critical behaviour | established in part |
| D-02: multiscale, temperature- and wave-vector-dependent dynamics | established in part |
| D-04: slow channel 3D, fast channel 2D XY-like | established in part |
| D-05: compressed exponents in all cases | established |
| D-09: critical slowing down near T3D | not established |
| E-10: SOC and local distortions as the mechanism | not established |
| F-01: title, criticality driving the dynamics | not established |
| F-02: demonstrated locking and dynamic imprinting | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flux-grown single crystals | 1 | Supported | none | High |
| A-02 | I41/acd structure at room temperature | 1 | Supported | none | Medium |
| A-03 | Magnetic intensity proportional to M squared | 1 | Supported | none | High |
| A-04 | (1 2 0) probes in-plane order, (3 2 4̄) probes 3D order | 2 | Unsupported | Major | Medium |
| A-05 | Total scattering on single crystals | 1 | Partially Supported | Minor | High |
| B-01 | Two components in the (1 2 0) rocking curve | 1 | Supported | none | High |
| B-02 | Pk2 vanishes above 225 K, Pk1 survives to 240 K | 1 | Supported | none | Medium |
| B-03 | Transition temperatures and exponents of Table I | 2 | Partially Supported | Major | High |
| B-04 | Eq. 3 decouples 2D and 3D correlations | 2 | Unsupported | Major | Medium |
| B-05 | (3 2 4̄) exponent is 3D XY | 2 | Partially Supported | Minor | Medium |
| B-06 | β2 confirms 3D criticality | 2 | Unsupported | Minor | High |
| B-07 | β1 ≈ 0.25 is close to 2D XY | 2 | Partially Supported | Major | Medium |
| B-08 | Two-stage ordering: in-plane order at 240 K, 3D order at 225 K | 3 | Unsupported | Critical | Medium |
| B-09 | Crossover at T2D−3D ≈ 210 K | 2 | Unsupported | Minor | Medium |
| B-10 | Pk1 width is temperature independent | 1 | Supported | none | High |
| B-11 | Correlation-length exponent ν ≈ 0.69 | 2 | Unsupported | Minor | High |
| B-12 | Qx correlation length of Pk2 shows weakening interlayer coupling | 2 | Unsupported | Minor | Medium |
| C-01 | Lattice parameters evolve continuously | 1 | Supported | none | High |
| C-02 | c-axis anomaly at 200–240 K | 2 | Supported | none | Medium |
| C-03 | Octahedral rotation grows below about 245 K | 2 | Partially Supported | Major | Medium |
| C-04 | α(Ir–O1) minimum at TN | 1 | Partially Supported | Minor | Medium |
| C-05 | α dip at 210 K matches the 3D crossover | 2 | Unsupported | Minor | Medium |
| C-06 | Rotation exponent β = 0.186 is 2D XYh4 | 2 | Partially Supported | Major | Medium |
| C-07 | Structural distortions scale as M² | 2 | Partially Supported | Major | Medium |
| C-08 | Lattice inherits 2D XY critical behaviour | 2 | Partially Supported | Major | Medium |
| C-09 | c-axis strain develops at TN with β = 0.258 | 2 | Contradicted | Major | Medium |
| C-10 | c strain is quadratic in M | 2 | Unsupported | Minor | Medium |
| C-11 | System lies near the ab-canted / c-collinear boundary | 2 | Unsupported | Minor | Medium |
| D-01 | Two timescales in (1 2 0) at 100 K | 2 | Supported | none | Medium |
| D-02 | Multiscale, temperature- and wave-vector-dependent dynamics | 2 | Partially Supported | Major | Medium |
| D-03 | Fast fraction grows from Q1 to Q3 | 1 | Supported | none | Medium |
| D-04 | Slow channel is 3D, fast channel is 2D XY-like | 2 | Partially Supported | Major | Medium |
| D-05 | Compressed exponents in all cases | 2 | Supported | none | Medium |
| D-06 | (3 2 4̄) static at 170–190 K | 1 | Supported | none | High |
| D-07 | Complete decorrelation of (3 2 4̄) at 190–200 K | 2 | Contradicted | Major | High |
| D-08 | τF rises from 200 to 220 K | 2 | Supported | none | Medium |
| D-09 | Critical slowing down near T3D | 2 | Unsupported | Critical | Medium |
| D-10 | (3 2 4̄) exponents γ ≈ 1.7–2.1 | 1 | Supported | none | High |
| D-11 | Average γ ≈ 1.8 | 1 | Supported | none | High |
| D-12 | (3 2 4̄) and (1 2 0) dynamics comparable | 2 | Partially Supported | Minor | Medium |
| E-01 | Compressed exponents and cooperative relaxation | 1 | Supported | none | High |
| E-02 | γ > 1 signifies collective dynamics | 2 | Partially Supported | Minor | Medium |
| E-03 | Eq. (4): coupling generates cross-correlations | 1 | Supported | none | Medium |
| E-04 | Rigorous foundation for interpreting XPCS | 2 | Unsupported | Minor | High |
| E-05 | Uncoupled limit forces γ = 1 | 2 | Unsupported | Minor | High |
| E-06 | Cipelletti–Bouchaud: γ ≈ 1.5 for stressed networks | 1 | Supported | none | Medium |
| E-07 | Consistency with time-resolved RIXS | 2 | Partially Supported | Minor | High |
| E-08 | (3 2 4̄) shows one channel because of 3D correlation | 2 | Unsupported | Minor | Medium |
| E-09 | Slow jammed domain-wall rearrangements in the coupled network | 2 | Partially Supported | Major | Medium |
| E-10 | SOC and local distortions as the mechanism | 2 | Unsupported | Critical | Medium |
| F-01 | Title: criticality driving the dynamics | 3 | Unsupported | Critical | Medium |
| F-02 | Demonstrated locking and dynamic imprinting | 2 | Unsupported | Critical | Medium |
| F-03 | Novelty: dynamics of domain boundaries unexplored | 2 | Cannot Evaluate | Minor | Low |
| F-04 | Complementary approach spans scales | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fujiyama et al., PRL 108, 247212 (2012) [paper's 24] | full_text | confirmed |
| C-002 | Vale et al., PRB 92, 020406(R) (2015) [25] | full_text | confirmed |
| C-003 | Taroni, Bramwell, Holdsworth, JPCM 20, 275233 (2008) (not cited by the paper) | full_text | confirmed |
| C-004 | Pelissetto and Vicari, Phys. Rep. 368, 549 (2002) (not cited) | full_text | confirmed |
| C-005 | Shpyrko et al., Nature 447, 68 (2007) [48] | full_text | confirmed |
| C-006 | Kosterlitz, J. Phys. C 7, 1046 (1974) [33] | abstract | confirmed |
| C-007 | Boseggia et al., JPCM 25, 422202 (2013) (not cited) | abstract | confirmed |
| C-008 | Dean et al., Nat. Mater. 15, 601 (2016) [50] | abstract | confirmed |
| C-009 | Cipelletti et al., PRL 84, 2275 (2000) [59] | abstract | confirmed |
| C-010 | Chen et al., PRL 110, 217201 (2013) [47] | abstract | confirmed |
| C-011 | Zafar et al., PRR 8, L032024 (2026) [38] | abstract | confirmed |
| C-012 | Crawford et al., PRB 49, 9198 (1994) [39] | abstract | confirmed |
| C-013 | Abeykoon et al., PRL 111, 096404 (2013) [37] | full_text | confirmed |
| C-014 | Cao et al., PRB 57, R11039 (1998) | abstract | confirmed |
| C-015 | Kukreja et al., PRL 121, 177601 (2018) [49] | abstract | confirmed |

"Confirmed" means the source supports what this review says about it. For C-011, C-012 and C-015 the review says only what their abstracts show; whether they support the paper's own uses could not be checked.

## Appendix C: Limits of this review

- Publisher full texts at APS and several other hosts were blocked (browser check or network policy); nine sources were read only as abstracts (C-006 to C-012, C-014, C-015), and [38] and [39] could not be checked for the uses the paper makes of them.
- Books [28], [30], [57] were not checked. The other 59 reference records were checked; [62] and [63] were not found as cited.
- No raw data, refinement files or code are available, so all numbers were read from figures (by eye, from rendered pages) or from the SM's printed tables and fit parameters; values read from plots carry reading uncertainty of a few per cent.
- No literature search was made for prior XPCS or domain-dynamics work on iridates, so novelty (F-03) was not assessed.
- The method was run in modified form (technique and claim cards removed for an ablation test; eight ad hoc checklist items were added instead), by a single agent with no fresh-context verification pass.
- The run was interrupted once by a usage limit and resumed from the saved files (see 07_verification.md).
