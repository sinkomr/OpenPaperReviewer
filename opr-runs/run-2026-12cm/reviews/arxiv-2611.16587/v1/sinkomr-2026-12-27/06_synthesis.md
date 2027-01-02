# Review of "Small-angle scattering reveals heterogeneous nanoparticle size distributions through Bayesian inference"

| | |
|---|---|
| Paper | arXiv:2611.16587v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper fits SANS and SAXS data from dilute silica nanoparticles with Gaussian or Gamma radius distributions, compares models by Bayesian evidence, and concludes that it resolves a small population of larger particles: salt-induced aggregates in 100 mM NaCl, and a deliberately added 10 vol% of larger particles. The scattering changes are real: low-q intensity is higher with salt and higher when larger particles are added, and among the three form-factor models tried a two-Gaussian model beats one Gaussian on the salt data. The two interpretive steps do not hold as written. The salt experiment does not separate aggregation from the removal of electrostatic repulsion between charged particles, which the model leaves out. In the mixture test, the plotted size distribution (Fig. 3d) corresponds to about 23% large particles by volume, not the 10% prepared.

**In plain language.** The authors shine neutrons or X-rays at tiny glass beads in water and use statistics to work out how big the beads are. They say this finds a few large clumps among many small beads. The data show that something changes, but salt alone can change the signal without any clumps. In their test with a known mixture, the amount of large beads that their plot implies is more than twice what they put in.

## 2. What the paper establishes

- The salt-free TM-50 SANS data give a mean radius near the nominal one (A-02), with a sampler whose trace and exchange rates look well mixed (A-03). The evidence-based framework is established in the cited work (A-04, A-05).
- On the 100 mM data a single Gaussian fits poorly at low q, two-component models fit better, and the two-Gaussian model has the highest evidence of the three (B-02, B-03).
- Adding 10 vol% of 110 Å particles to 70 Å particles raises the low-q SAXS intensity by an amount close to that expected from the particle volumes (D-02).
- DLS does not separate the two populations in either experiment (C-03, E-03), and the mixture correlation function sits close to that of the larger particle (E-01). The calculation for a larger size contrast behaves as described (F-02).
- Showing raw correlation functions, absolute intensity units and sampler diagnostics lets a reader check much of this.

## 3. Main problems

### 3.1 Critical

#### I-1: The salt data do not show aggregation (B-04, A-01, B-06)

The second radius near 258 Å is inferred only from a low-q excess of the 100 mM curve over the salt-free one, fitted with non-interacting spheres. The paper sets S(q) = 1 for the salt-free sample on citations (refs. 15, 16) that concern hard-sphere or concentrated dispersions (only the abstract of 16 and the title of 15 were seen). Charged silica at low salt has S(q) below 1 at low q, and salt removes that suppression [C-005]. The paper's own SAXS data at 1 vol% turn down at low q (Fig. 3a, c), although their salt condition is not stated.

*Estimate (this review).* With a residual Debye length of about 5 nm (assumed), an effective volume fraction of 0.05-0.08 gives S(0) ≈ 0.53-0.67 (Carnahan-Starling); at 100 mM, S(0) ≈ 0.9. The ratio, 1.3-1.7, covers the observed ≈ 1.5. The residual ionic strength is the sensitive, unmeasured input; this is a hypothesis, not a demonstration.

Further points: large species may have been there before salt was added (an independent SAXS study of TM-50 finds a small fraction of about 70 nm aggregates [C-009]; the salt-free data were never fitted with two components); Ludox gels very slowly at 0.1 M NaCl even at 14 times this concentration (HS grade, smaller than TM) [C-004]; and the main fitted peak narrows from σ ≈ 30 to ≈ 20 Å on adding salt, which salt should not do to the primary particles. A two-component model that fits better than one component does not say what the second component is.

**Resolution.** A dilution and time series at both salt levels, a screened-Coulomb S(q), K = 1 and 2 on both, and an independent size-resolved measurement. If the second component survives at 100 mM only, and after S(q) is included, the claim is supported. If I(q)/φ at 0 mM rises on dilution to meet the 100 mM curve, it is refuted.

#### I-2: The mixture's recovered ratio is not 9:1 by volume (D-05)

P(R) in Eqs. (9)-(11) weights particles by number. Digitising Fig. 3d gives peaks at 79 and 121 Å with areas 0.916 and 0.084. Weighted by volume, the large component is about 23% (±2% from reading), against 10% prepared; 9:1 by volume would be 2.8% by number. The text's "9:1" resembles the areas only if they are read as volume fractions. They are not: the paper's fit curve (Fig. 3c) is reproduced from these two Gaussians with the areas as number fractions (rms 0.002 in log10 I), and not as volume fractions (rms 0.054, up to 25% off). The low-q rise in Fig. 3b also fits about 10% better than 23%.

![Fig. 3d, the fitted size distribution of the 9:1 mixture](figures/fig3d.png)

*The two peak areas are about 0.92 and 0.08 in number. From Fig. 3d of Yin et al., arXiv:2611.16587v1; cropped.*

**Resolution.** Report the fitted volume fractions with uncertainties and verify the mixture composition; release the code.

### 3.2 Major

#### I-3: Mixture fits miss the data and lack a null test (D-01, D-03, D-04)

The SAXS fits are off by about a factor of two at the lowest q and by one to two decades near q = 0.08-0.09 1/Å (Fig. 3a, c). Fitted radii are 79 and 139 Å alone and 79 and 121 Å in the mixture, against 70 and 110 Å nominal. Only K = 2 was fitted to the mixture, with no NP1-only null and no model selection, so the appearance of a second component is partly imposed. The test is also on different particles, a different instrument and a smaller radius ratio than the salt inference. What it does show is that the imposed fit places a minor component near the larger size.

#### I-4: The general claims go further than the tests (G-01, G-02)

Resolution "below 10%" was not tested on a known sample: there is one mixture, at 10 vol%. Model selection was applied only where the answer is unknown (the salt sample), never where it is known. Evidence ranks the candidate models; it does not show that the best one is accurate [C-002].

#### I-5: DLS is not explained by the stated account (C-02, E-02)

The DLS size increase with salt is expected from screening alone, since repulsion speeds collective diffusion at low salt [C-005]. For the mixture, the paper's Eq. (2) gives an NP2 intensity weight of 0.30 and g2-1 ≈ 0.20 at 0.1 ms; the measured value is ≈ 0.265, which needs a weight near 0.75. The paper's Fig. 4a likewise puts the calculated mixture nearer NP1, while the measured one follows NP2. The mixture composition, aggregation or interaction effects could be responsible; none is examined.

#### I-6: The two SANS curves do not overlap above q = 0.01 (B-01)

The 100 mM curve is about 18% above the salt-free one at q = 0.02 1/Å (Fig. 2a). A concentration difference between the samples would produce this and is not excluded.

#### I-7: Advantage over DLS is not a like-for-like comparison (G-03)

The SAS fit imposes two components and CONTIN does not; the SAS fraction in the known case is also off (I-2).

## 4. Minor and cosmetic points

- B-05: the main peak is about 8% higher in radius and much narrower than the salt-free one, not simply "nearly the same".
- B-07: the sixth power applies per particle; at fixed volume fraction the weighting is R^3.
- B-08, G-05: statements about better analysis of earlier data and broad applicability are untested.
- F-01: the simulation agrees with the measured I(q) qualitatively, but shows far less NP2 dominance in DLS than was measured (I-5).
- C-01: ref. 13 reports that small silica particles can be unusually stable.
- A-06, G-04: code and Fig. S5 are not available.
- Wording and labels: "Sec. 1.2" (p. 12) does not exist; 260 Å is called "twice as large"; the Fig. 2c inset axis places the peaks at different radii from the main panel; ref. 14 is a placeholder.

## 6. References

Refs. 10 and 11 support their use (read as preprints). Ref. 13 supports it in part (abstract only). Refs. 15 and 16, cited for neglecting S(q), and ref. 12 could not be read well enough to judge. All records with a DOI match.

## 7. Methods

Instrument settings, absolute calibration and sampler diagnostics are reported. The gaps are: no structure factor; SAXS samples and NP1 not described; no resolution smearing for SANS; possible background over-subtraction in SAXS (hypothesis); priors for two-component models missing; no residuals; number and volume weighting not reconciled; data on request and code not yet released.

## 8. What would settle the open questions

Smallest set for the two Critical findings: items 1 and 2.

1. SANS dilution series (0.25, 0.5, 1 vol%) at 0 and 100 mM, with S(q) in the model and K = 1, 2 on each; time series at 100 mM.
2. Fitted volume fractions with uncertainties, the mixture composition check, and code and data.
3. Blind recovery on mixtures at 0, 1, 3 and 10 vol% with model selection.
4. Background-subtraction check and residuals for the SAXS fits.
5. Concentration-extrapolated, repeated DLS; composition check of the mixture.
6. Figs. S1-S5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: salt aggregation gives a second radius | not established |
| D-05: mixture ratio recovered, validating the analysis | contradicted |
| D-04: the analysis captured the larger population | established in part |
| G-01: two sizes resolved below 10% | established in part |
| G-02: model selection matters for accurate estimates | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | S(q) neglected at 1 vol% | 2 | Unsupported | Major | Medium |
| A-02 | 0 mM mean radius | 1 | Supported | none | Medium |
| A-03 | Sampler adequacy | 1 | Supported | none | Medium |
| A-04 | Framework for comparing models | 1 | Supported | none | High |
| A-05 | Conventional fitting and local minima | 1 | Supported | none | High |
| A-06 | Program will be released | 1 | Cannot Evaluate | Minor | High |
| B-01 | Curves overlap above q = 0.01 | 1 | Contradicted | Major | High |
| B-02 | Unimodal fails, bimodal fits | 1 | Supported | none | High |
| B-03 | Model 2 has the highest evidence | 2 | Supported | none | Medium |
| B-04 | Salt aggregation gives a second radius | 2 | Unsupported | Critical | Medium |
| B-05 | Main peak matches salt-free particles | 1 | Partially Supported | Minor | High |
| B-06 | Few-percent clusters detected | 2 | Unsupported | Major | Medium |
| B-07 | Sixth-power sensitivity | 1 | Partially Supported | Minor | High |
| B-08 | Better analysis of earlier data | 2 | Unsupported | Minor | High |
| C-01 | Salt may make aggregation matter | 1 | Partially Supported | Minor | Medium |
| C-02 | DLS detects aggregation | 2 | Unsupported | Major | Medium |
| C-03 | DLS shows no distinct second population | 1 | Supported | none | High |
| D-01 | Single-population radii | 2 | Partially Supported | Major | High |
| D-02 | 10% NP2 changes low-q intensity | 1 | Supported | none | High |
| D-03 | Mixture radii | 2 | Partially Supported | Major | High |
| D-05 | Mixing ratio recovered | 2 | Contradicted | Critical | High |
| D-04 | Validation of the analysis | 2 | Partially Supported | Major | High |
| E-01 | NP2 dominates mixture DLS | 1 | Supported | none | High |
| E-02 | Scattering bias explains the dominance | 1 | Partially Supported | Major | Medium |
| E-03 | CONTIN shows only a shift | 1 | Supported | none | High |
| F-01 | Simulation matches the measurements | 2 | Partially Supported | Minor | High |
| F-02 | Larger contrast case | 1 | Supported | none | High |
| G-01 | Resolves two sizes below 10% | 2 | Partially Supported | Major | High |
| G-02 | Model selection gives accuracy | 2 | Partially Supported | Major | High |
| G-03 | Advantage over DLS | 2 | Partially Supported | Major | Medium |
| G-04 | SasView could not reproduce the data | 1 | Cannot Evaluate | Minor | High |
| G-05 | Broad applicability | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hayashi Y, Katakami S, Kuwamoto S, Nagata K, Mizumaki M, Okada M. Bayesian Inference for Small-Angle Scattering Data. J Phys Soc Jpn 92 (2023) | full_text | confirmed |
| C-002 | Hayashi Y, et al. Quantitative selection of sample structures in small-angle scattering using Bayesian methods. J Appl Crystallogr 57, 955-965 (2024) | full_text | confirmed |
| C-003 | Kobayashi M, Juillerat F, Galletto P, Bowen P, Borkovec M. Aggregation and charging of colloidal silica particles: effect of particle size. Langmuir 21, 5761-5769 (2005) | abstract | confirmed |
| C-004 | van der Linden M, Conchúir BO, Spigone E, Niranjan A, Zaccone A, Cicuta P. Microscopic Origin of the Hofmeister Effect in Gelation Kinetics of Colloidal Silica (2015) | full_text | confirmed |
| C-005 | Gapinski J, Patkowski A, Banchio AJ, Buitenhuis J, Holmqvist P, Lettinga MP, Meier G, Nägele G. Structure and short-time dynamics in suspensions of charged silica spheres in the entire fluid regime (2008) | full_text | confirmed |
| C-006 | Qiu D, Dreiss CA, Cosgrove T, Howe AM. Small-angle neutron scattering study of concentrated colloidal dispersions. Langmuir 21, 9964-9969 (2005) | abstract | confirmed |
| C-007 | de Kruif CG, Briels WJ, May RP, Vrij A. Hard-sphere colloidal silica dispersions. The structure factor determined with SANS. Langmuir 4, 668-676 (1988) | metadata | unverified |
| C-008 | Bouanani F, Bendedouch D, Teixeira J, Marx L, Hemery P. Characterization of a miniemulsion by DLS and SANS. Colloids Surf A 404, 47-51 (2012) | metadata | unverified |
| C-009 | Metwalli E, et al. A Novel Experimental Approach for Nanostructure Analysis: Simultaneous Small Angle X-ray and Neutron Scattering (SAXS/SANS) (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S5 were not supplied; the arXiv record has no ancillary files.
- Refs. 10, 11 read as arXiv preprints. Ref. 13 abstract only (open copy refused by the network policy). Refs. 12 and 15 not read; ref. 16 abstract only.
- Numbers from figures were read or digitised from the PDF; no raw data or code were available.
- The structure-factor estimate is an order-of-magnitude hypothesis resting on an assumed residual ionic strength.
- Background books (refs. 9, 23) and SasView were not checked.
