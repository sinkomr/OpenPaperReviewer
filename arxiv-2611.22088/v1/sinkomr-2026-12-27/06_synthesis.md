# Review of "Second Harmonic Flexoelectricity"

| | |
|---|---|
| Paper | arXiv:2611.22088v1 |
| Notices on the paper | none found (arXiv abstract page, single version) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that bending poled ferroelectric beams produces charge at twice the bending frequency, explains this as an intrinsic quadratic flexoelectric term growing as thickness squared, and builds an electrode layout that selects the first or second harmonic. The frequency-doubled signal and the outputs of the two electrode connections are shown. The explanation is not. The model's thickness-squared term nearly cancels, and changes sign, once the electrostatics of an insulating short-circuited beam are included, unless mobile charge screens the beam, which is neither invoked nor tested. The measured second harmonic also grows nearly as the cube of the strain gradient, so the tabulated quadratic coefficients are not defined by the data shown. Stretching of the clamped beam, a piezoelectric effect, is an untested alternative of the right size.

**In plain language.** Bending these ceramics really does give an electrical signal at double the bending rate. The paper's reason for it has a gap in the physics, and its own numbers do not follow the simple squared law it states. Part of the signal may come from how the sample is held.

## 2. What the paper establishes

- Poled BaTiO3 beams in this rig emit a strong second harmonic (D-01), larger in thicker beams at the same gradient (D-06), and it disappears above the Curie point (D-08). At a given gradient it rises steeply with thickness.
- Connecting two oppositely poled halves one way gives a fundamental only, the other way a second harmonic only, as far as the traces of Fig. 4 show (E-04, E-05; one supplementary trace conflicts, see section 4).
- The Landau algebra, under its stated assumption of no electric field, recomputes correctly (B-01).
- The film is about 8 nm and oriented (C-04), and one coercive branch varies non-monotonically with tip load at one site (C-05).
- Methods done well: the harmonics are visible directly in the time traces and agree between the spectrum and the plotted amplitudes; a measurement above the Curie point is included; the linear tensor-parity background is correct (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The thickness-squared mechanism does not survive electrostatics (B-03)

Calculation from the paper's Eq. 1 and M1.4: with no free charge D is uniform and short circuit gives ∫E dz = 0. In a high-permittivity ferroelectric the polarization then stays nearly uniform across the thickness, and the term odd in z that produces the h² contribution is suppressed. To second order it is multiplied by about -2ε0εb/χ: for ε_r = 1800 (Fig. S2) and an assumed background permittivity εb of 10 to 100, 1% to 11% of its size, with the opposite sign. The thickness-independent f² term is unaffected. The assumption is no internal screening on the 1 s time scale; if carriers screen, the term returns but depends on conductivity and frequency. Tagantsev and Yurkov show that the depolarizing field controls the related surface-piezoelectric response (C-004). What the data keep is that the harmonic grows with thickness (D-06), not why. Resolution: a model with D continuity, and a frequency and conductivity study if screening is proposed.

### 3.2 Major

#### I-2: Neglecting depolarization changes the result qualitatively (B-02, D-05)

The paper says the neglected depolarization "may reduce them quantitatively" (p.6) and takes the agreement of A ≈ 60 with theory as validation. By the calculation in I-1 the h² term is reduced by one to two orders and reversed, so the agreement does not test the model. The predicted A also depends on an unstated transverse ratio and susceptibility.

#### I-3: The quadratic law and its coefficients do not follow from the data (D-04, E-07)

Re-digitized from Fig. S11, the second-harmonic amplitude against G has log-log slopes of about 2.7 to 3.0. Amplitude divided by G² changes by a factor of up to about 3 within one sample, and the Table S1 value for 1.5 mm (140 µC) exceeds both measured ratios (73, 96). The paper's own dashed curves are not pure parabolas: they follow about G^2.7 for the three thinner samples, or a parabola with a large negative linear term whose quadratic coefficient is about twice the tabulated one. How w was obtained is not stated. A pure G² law would give flat lines in the plot below. A steep rise of the harmonic with thickness at fixed G (roughly h² to h^2.7) does stand; a coefficient proportional to h², and a voltage "perfectly proportional to the square of deformation", do not.

![Second-harmonic amplitude over G squared against G, from Fig. S11, with Table S1 values](figures/s11_over_G2.png)

*What to look at. Redrawn from points digitized from Fig. S11 of Wang et al., arXiv:2611.22088v1; the horizontal dashed lines are the w values of Table S1, not the paper's fit curves; reading uncertainty about ±2 µC/m² on each amplitude.*

Resolution: raw amplitudes and the fit, with exponents and uncertainties.

#### I-4: Universality and intrinsic origin are not shown (A-04, A-05, A-07)

A second harmonic appears from about 0.3-1 m-1 in a few poled samples. "All thickness", "all curvatures" and "intrinsic" are not shown, and the factor of millions compares a lattice-model threshold with a signal not shown to be of the same kind. If the driven clamp restrains the beam axially, stretching (mean strain 0.6 (δ/L)², with L ≈ 14.5 mm inferred and d31 assumed) gives a 2f charge amplitude of roughly 130-170 µC/m² at 100 µm displacement, against 175 measured. It flips with poling, so the electrode test cannot exclude it. It does not explain the G³ or thickness dependence by itself. This is a hypothesis; an axially free fixture would test it.

#### I-5: The "physical parameters" prediction uses measured inputs (B-06)

G' = 0.28 m-1 equals µ/(2w) from the measured 35 µC/m and 62 µC. With the paper's µ = χf and f = 1-10 V, µ would be about 0.016-0.16 µC/m, hundreds of times smaller. The paper attributes large measured coefficients to piezoelectric contributions (p.8), which means G' is not predicted by the model. The formula G' = χf/(Ah²) also lacks a factor 1/2.

#### I-6: The thin-film and DFT "verification" is not one (C-03, C-06, C-07)

The DFT gradient is given as 1e5 (Fig. 2C axis) and 1e7 m-1 (Methods IV). The film value rests on a parabola through one coercive branch at one site, while the other branch is drawn with a straight line. The two values differ fourfold.

## 4. Minor and cosmetic points

- Fig. S16F (single capacitor c-d, high drive) is the mirror image of S16C (a-b) in both harmonics. The model and Fig. 4 need the same fundamental and an opposite second harmonic: as plotted, ac-bd would give almost nothing and ad-bc both harmonics. A corrected or explained panel is needed (E-04, E-05).
- "Nonlinearity at 0.01 per metre" (p.3) is supported by no trace; with the largest quoted w the expected harmonic there is about 0.007 µC/m² (A-06). The abstract's "1 m-1 or less" does not depend on it.
- The line drawn in Fig. 3D has a slope near 52 µC/m while the label says 35; series slopes range about 38-75 and some bend upward (D-03).
- The threshold 3f/(qP0) is 5-47 nm with the paper's values, not 1-10 µm (B-04). The mm samples are then even further into the thick limit; the 8 nm film is in the thin limit only for f near the upper end of its range.
- The "insensitive to inversion" premise holds for the linear tensor; quadratic terms in polar crystals were predicted earlier (A-02).
- Eq. 4 text says total polarization is zero at G'; it is the effective coefficient that is zero (B-05).
- Fig. 2C's printed formula misses its points, though the drawn curve follows them (C-01). "Good agreement" with Ref. 19 is order-of-magnitude, fixed-E only (C-02).
- Fig. 1C curves use w ≈ 24, 43, 80, 160, not the tabulated values (D-07).
- At five times G' the second harmonic is three times the first, not "comparable" (D-02).
- "Only because of ferroelectricity" means the poled state is needed (D-09). The sign-of-coefficient explanation of literature scatter is untested (D-10).
- PMN-PT: low-drive traces imply linear coefficients 80-180 µC/m against fitted 36-210 (E-01, E-02); "10 times" compares different units (E-03).
- The unpoled-linearity explanation has no unpoled control, and Ref. 22 is on paraelectric crystals (E-06).
- "Functional void" is not tested against a transfer curve (E-08).
- Refs. 8 and 9 have wrong volume and page numbers: published as Nature Physics 21, 1587 (C-008) and Nature Materials 24, 1533 (C-009). Refs. 15 and 25 are not cited in the text. No data availability statement.

## 6. References

Ref. 12 supports the 1e7 m-1 expectation and also predicts inversion-sensitive quadratic terms. Ref. 14 supports bimorph-like behaviour of asymmetric piezoelectrics, which also offers an explanation of the large linear coefficient; it gives no G² term. Ref. 19 agrees in order of magnitude only. Refs. 22, 20 and 13 were read as abstracts.

## 7. Methods

Frequency separation of the harmonics is sound. Gaps: how w is extracted; beam geometry, electrode position and amplifier settings; possible axial tension at the clamps; poling conditions, d33, replicates and an unpoled control; electrostatics in the model; repeats in PFM; convergence and strain amplitude in DFT; data availability.

## 8. What would settle the open questions

1. (Resolves Critical) Solve the model with D continuity and short circuit; measure 2f from 0.1 to 100 Hz and report sample resistivity.
2. Release raw waveforms and the fit; show 2f against G on log axes over a decade for each specimen.
3. Repeat on an axially free four-point fixture with strain gauges on both faces.
4. Unpoled and reverse-poled controls, replicates, d33 and geometry; simultaneous single-capacitor and connected records.
5. Film measurements at several sites with random load order; DFT strain amplitudes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: wrong for all thickness and curvature, intrinsic quadratic term | established in part |
| A-05: persists to 1 m-1 or less | established in part |
| A-07: millions of times below expectation | established in part |
| D-01: second harmonic generated | established |
| B-03: thickness-squared term dominates | not established |
| D-04: second harmonic (coefficient) proportional to thickness squared | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | universality and inversion | 1 | Supported | none | High |
| A-02 | the assumption being overturned | 2 | Partially Supported | Minor | High |
| A-03 | nonlinear regime at 1e7 | 2 | Supported | none | Medium |
| A-04 | assumption wrong at all thickness and curvature | 3 | Partially Supported | Major | High |
| A-05 | persists to 1 per metre or less | 3 | Partially Supported | Major | High |
| A-06 | nonlinearity at 1e-2 | 3 | Unsupported | Minor | High |
| A-07 | millions of times smaller | 2 | Partially Supported | Major | High |
| B-01 | Eq. 3 algebra | 2 | Supported | none | High |
| B-02 | depolarization is harmless | 3 | Contradicted | Major | High |
| B-03 | flexo-thickness mechanism dominates | 3 | Unsupported | Critical | Medium |
| B-04 | threshold thickness | 2 | Contradicted | Minor | High |
| B-05 | neutral gradient in thin films | 2 | Partially Supported | Minor | Medium |
| B-06 | substituting physical parameters gives G prime | 2 | Partially Supported | Major | High |
| C-01 | DFT parabola | 2 | Partially Supported | Minor | Medium |
| C-02 | DFT linear coefficient | 2 | Partially Supported | Minor | Medium |
| C-03 | DFT neutral gradient agrees | 3 | Unsupported | Major | Medium |
| C-04 | film thickness and quality | 1 | Supported | none | Medium |
| C-05 | coercive voltages versus gradient | 2 | Supported | none | Medium |
| C-06 | film neutral gradient matches | 3 | Unsupported | Major | Medium |
| C-07 | verified two independent ways | 2 | Unsupported | Major | Medium |
| D-01 | second harmonic generated | 2 | Supported | none | High |
| D-02 | low gradients are linear | 2 | Partially Supported | Minor | High |
| D-03 | common linear coefficient | 2 | Contradicted | Minor | High |
| D-04 | quadratic coefficient proportional to thickness squared | 3 | Partially Supported | Major | High |
| D-05 | A agrees with theory | 3 | Unsupported | Major | High |
| D-06 | thicker samples stronger | 2 | Supported | none | Medium |
| D-07 | Fig. 1C construction | 2 | Contradicted | Minor | High |
| D-08 | vanishes above Curie temperature | 1 | Supported | none | High |
| D-09 | exists only because of ferroelectricity | 2 | Partially Supported | Minor | Medium |
| D-10 | effective coefficient sign | 2 | Unsupported | Minor | Medium |
| E-01 | PMN-PT same trends | 2 | Partially Supported | Minor | Medium |
| E-02 | not grain boundaries or composition | 2 | Partially Supported | Minor | Medium |
| E-03 | second order ten times first order | 1 | Unsupported | Minor | High |
| E-04 | parallel connection is pure first harmonic | 2 | Partially Supported | Minor | Medium |
| E-05 | anti-parallel connection is pure second harmonic | 2 | Partially Supported | Minor | Medium |
| E-06 | explains linearity of unpoled ferroelectrics | 2 | Partially Supported | Minor | Medium |
| E-07 | voltage proportional to square of deformation | 3 | Contradicted | Major | High |
| E-08 | fills a functional void | 2 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Abdollahi et al., PRL 121, 205502 | full_text (preprint) | confirmed |
| C-002 | Chu and Yang, PRB 96, 104102 | full_text (preprint) | confirmed |
| C-003 | Hong and Vanderbilt, PRB 88, 174107 | full_text (preprint) | confirmed |
| C-004 | Tagantsev and Yurkov, JAP 112, 044103 | full_text (preprint) | confirmed |
| C-005 | Narvaez et al., PRL 115, 037601 | abstract | confirmed |
| C-006 | Ma and Cross, APL 88, 232902 | abstract | confirmed |
| C-007 | Wang et al., APL 115, 252905 | abstract | confirmed |
| C-008 | Wen et al., Nature Physics 21, 1587 | abstract | confirmed |
| C-009 | Wen et al., Nature Materials 24, 1533 | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; all graphical values were digitized from the PDF.
- Refs. 22, 20, 13, 8, 9 read as abstracts only; the open PDF of Ref. 22 was refused by the network policy. Ref. 11, 23, 24 and other background references were not opened. Outside sources were read as preprints, including the one the Critical finding uses (C-004).
- Beam geometry, clamp details and d31 are not reported; the stretching estimate rests on an inferred L and assumed d31.
- Sample resistivity and the background permittivity are not reported; the electrostatic calculation assumes no internal screening at 1 Hz and takes εb = 10-100.
- No search for prior work beyond the sources listed.
