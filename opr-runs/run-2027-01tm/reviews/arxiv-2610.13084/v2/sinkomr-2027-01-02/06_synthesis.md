# Review of "Evolution and breakdown of chiral anomaly in Weyl semiconductor tellurium"

| | |
|---|---|
| Paper | arXiv:2610.13084v2 (journal version: Commun. Phys. 2026, doi:10.1038/s42005-026-02901-3) |
| Notices on the paper | none found (arXiv abstract page and publisher page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary information was not read (the network policy refused its host), so claims resting only on it are marked Cannot Evaluate.

## 1. Summary

The paper reports longitudinal magnetotransport on three batches of Te up to about 58 T, and attributes the negative magnetoresistance to the chiral anomaly, its high-field linear part to the anomaly in the lowest Landau level, and a return to positive values to a charge-density wave. The observations of a large negative magnetoresistance in one sample and of a reversal at high field are supported by the data. The three interpretations are not established. The most important reason is that the evidence offered for them does not survive a check against the authors' own source data: the anomaly coefficient of the sample that carries the Fermi-level trend depends on a fit window that runs through large quantum oscillations and differs from the other batches, the linear law appears only in parts of one sample's data, and neither the model nor the exponential fits identify a density wave.

**In plain language.** Tellurium crystals do conduct much better in a strong magnetic field, and at the highest fields the effect partly reverses. The paper explains this with exotic quantum physics. The data shown do not yet tell that explanation apart from ordinary ones.

## 2. What the paper establishes

- Hole densities of the batches (A-02), and DFT band crossings well below the valence-band top (A-01).
- Log-periodic oscillations in B3, as reported before in Te (A-06).
- In B1-1, negative longitudinal MR of about -62 % at 45 T and 30 K, still -21 % at 290 K and 57.8 T (C-01).
- A reversal from negative to positive MR at low temperature in several samples (D-01), and a change of sign of dR/dT across it (D-06).
- The cited theory does predict a quadratic-to-linear crossover for Weyl valleys (C-03), and the upturn is not an SdH oscillation (D-03).

The source data are public, which made the checks below possible.

![Three plots redrawn from the paper's source data](figures/redrawn_source_data.png)

*What to look at: (a) the anomaly term with the quoted coefficient is far larger than anything in the curve; a fit over the drawn 0-14 T window (this review's, dash-dotted) cancels most of it with the other terms. (b) conductivity at 80 K bends upward over the 25-43 T fit window. (c) the full positive branch of B2-8, most of which lies above the plotted range of Fig. 4H. Redrawn by this review from the source data of Xue et al., Zenodo doi:10.5281/zenodo.21881442 (CC BY 4.0); the dashed, dash-dotted and dotted curves are added.*

## 3. Main problems

### 3.1 Critical

#### I-1: The chiral-anomaly origin is not established (B-10, C-09)

No Weyl node is shown inside the Fermi surface: the batches have E_F 2 to 35 meV below the valence-band top, while the quoted nodes are 0.2 and 0.36 eV down. In the published k.p model of the top valence band the lowest level at k_x = k_y = 0 is even in k_z, not a chiral branch (this review's inference from [C-002]). Negative longitudinal MR and linear positive magnetoconductance can both arise without an anomaly [C-003], [C-004]. The supporting fits are not robust (I-3, I-4). To resolve: Landau levels calculated at the measured E_F, showing chiral branches, plus the transport controls.

### 3.2 Major

#### I-2: The field-induced collective state is not identified (D-08)

The wording is cautious ("potential"), and p. 8 says the origin needs more work, so the claim survives as a hypothesis. The support is model curves with unstated parameters (I-5), exponential fits that other forms match (I-6), and a change of sign of dR/dT of modest size. None identifies a density wave. To resolve: non-ohmic transport or a thermodynamic signature along the crossover line.

#### I-3: The anomaly coefficient and its Fermi-level trend (B-04, B-05, B-06, B-07, B-08, B-09)

At fields well below Bc, C_W in Eq. (1) is barely separable from gamma C_WAL. Sample B1-4, with the largest C_W (688), has MR between -3 % and +4 % below 9 T, whereas the anomaly term alone would give -28 % at 9 T. Its fit runs over about 0-14 T (Fig. 2C), through large quantum oscillations; a refit over that window reproduces the value (670 to 685), but windows ending at 5-11 T give about -10 to 260 and at 11.5-13.5 T about 1000 to 4700. The other batches are fitted only to about 3.8 T (B2-14) and 2.5 T (B3-30). Without the WAL terms the B1-4 coefficient is negative for windows up to 11 T, so the ordering is not independent of the fit choices. With the paper's own numbers rho0 C_W is twice as large for B1-4 as for B2-14, so its small resistivity does not explain its smaller raw effect. The C_W(T) formula needs mu of 2 to 5 meV. E_F differs between batches by 33 meV against a 165-198 meV distance from the node. The peak negative MR is larger in B1-1 than in B2-8, which is the part that stands. To resolve: one window rule, covariances, and several samples per batch.

#### I-4: Linear magnetoconductance and the exclusion of impurities (C-05, C-06, C-07, C-08, E-01)

B1-1 is close to linear over 25-43 T at 30 and 50 K, and above about 40 T at 80 K. Over the 25-43 T window whose ratio Fig. 3D plots, the linear coefficient b is negative at 80-290 K and the curve bends upward; plotting |b|/|a| hides this. At 4.2 and 10 K neither form fits. In B2-8 the conductivity falls beyond its peak. The cited impurity theory [C-003], and [C-004], allow linear behaviour. The larger |b| of B1-1, also at matched temperatures, compares two batches of unknown impurity content over unlike windows. To resolve: d sigma/dB against B for all samples.

#### I-5: The CDW model is not shown to reproduce the measurements (D-04, D-05)

The model assumes linear valleys of opposite chirality; which Te states these are is not said, and H and H' are time-reversal partners. The curves in Fig. 4E pass near the sign-change fields, with parameters not given. The one calculated case (E_F = 24 meV, none of the batches; a simulation, not a fit to a sample) gives MR of order 1e10 % at 44 T and 2 K against -57 % measured, and an onset of about 35-48 T, far from the 1.6-14 T of B2 and B3. To resolve: the calculation on the Te band at each batch's E_F.

#### I-6: The exponential fits do not identify an activated law (D-07)

Exponentials describe the windows plotted in Figs. 4G-I, including the whole branch of B1-1 and B3-30, but only short post-minimum segments of B2-8 are fitted, one exponential does not cover its whole branch, and power laws or quadratics fit about as well. To resolve: competing fits over the whole branch.

## 4. Minor and cosmetic points

- A-03: E_F values recompute, but rest on an isotropic parabolic band; the B2 SdH density gives 17 meV, not 9.
- A-04: the neck-belly assignment of the two SdH frequencies is in tension with the published band model (low confidence).
- A-05, B-02, B-03, D-02, D-09: rest on supplementary figures or notes not read. B-02 matters most: it is the control against current-path artefacts.
- C-07 also bears on p. 8: [53] does not predict B^2 for neutral impurities in a Weyl system [C-003].
- B-01: "pronounced" NLMR in all batches is weak at low temperature in B3 and absent below 9 T in B1-4.
- C-02: no estimate of omega_c tau supports Landau quantization at 290 K.
- C-04: earlier reports of longitudinal linear MR exist [C-004].
- E-02: at 14 T and 290 K the MR is -0.7 %, far from device use.

## 6. References

[15]/[18] contain the C_W formula and [20] the crossover theory; both are model results. [53] and [54] do not support excluding impurity scattering, and [53] does not say what p. 8 attributes to it for neutral impurities. [27] was read in abstract only and could not be checked; [61] could not be checked for the order of the transition. [33] carries a correction notice (doi:10.1002/aelm.202300228), not read. Hirayama et al. [C-001], not cited, gives chiralities of Weyl nodes in Te.

## 7. Methods

Sound: wide field and temperature coverage, three doping levels, public source data, Hall and SdH agreement for B1. Gaps: fit windows shown only in figures and unlike between batches; no uncertainties or correlations; signs dropped in the quantum-limit analysis; model parameters unstated; sample numbers and mobilities not tabulated; artefact controls could not be assessed.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1, 2 and 5.

1. Landau-level spectrum and enclosed Berry charge of Te at each batch's E_F.
2. Contact-geometry (jetting) tests and angle dependence on the samples that carry the trend.
3. Non-ohmic or thermodynamic test for a density wave.
4. C_W with covariance and window dependence, under one window rule, for all samples.
5. d sigma/dB for all samples and temperatures.
6. The CDW calculation at each E_F with stated parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-08: NLMR grows as E_F moves toward the Weyl point | established in part |
| B-09: giant, tunable NLMR | established in part |
| B-10: arises from the chiral anomaly | not established |
| C-01: about -60 %, persists to room temperature | established |
| C-05: positive linear MC beyond the quantum limit | established in part |
| C-09: signature of the anomaly in the lowest Landau level | not established |
| D-01: reversal from negative to positive | established |
| D-08: field-induced collective state | established in part (only as a possibility) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Weyl points in the Te valence band | 1 | Supported | none | Medium |
| A-02 | Hole densities of the batches | 1 | Supported | none | Medium |
| A-03 | Fermi levels of the three batches | 2 | Partially Supported | Minor | Medium |
| A-04 | Two SdH frequencies from a dumbbell Fermi surface | 2 | Partially Supported | Minor | Low |
| A-05 | Nontrivial Berry phase and Weyl fermions from SdH | 2 | Cannot Evaluate | Minor | Low |
| A-06 | Log-periodic oscillations in B3 | 2 | Supported | none | Medium |
| B-01 | NLMR seen in all batches | 2 | Partially Supported | Minor | High |
| B-02 | Current jetting and contact artefacts excluded | 2 | Cannot Evaluate | Minor | Low |
| B-03 | Angle dependence supports the anomaly | 2 | Cannot Evaluate | Minor | Low |
| B-04 | C_W(T) follows the CME formula | 2 | Unsupported | Major | Medium |
| B-05 | Relative MR of B1 is compressed by its small resistivity | 2 | Unsupported | Major | High |
| B-06 | C_W ordering holds with or without WAL terms | 2 | Unsupported | Major | Medium |
| B-07 | C_W is larger nearer the Weyl node | 3 | Unsupported | Major | High |
| B-08 | NLMR grows as E_F moves to the Weyl point | 2 | Partially Supported | Major | Medium |
| B-09 | Giant NLMR tunable by E_F and field | 2 | Partially Supported | Major | High |
| B-10 | NLMR arises from the chiral anomaly | 3 | Unsupported | Critical | Medium |
| C-01 | Maximum -60 % and persistence to room temperature | 2 | Supported | none | Medium |
| C-02 | Large Landau gaps preserve quantization at room temperature | 2 | Unsupported | Minor | Medium |
| C-03 | Theory predicts a quadratic-to-linear crossover | 1 | Supported | none | High |
| C-04 | Linear NLMR awaited experimental validation | 2 | Partially Supported | Minor | Low |
| C-05 | Positive linear MC beyond the quantum limit | 2 | Partially Supported | Major | High |
| C-06 | Fit ratios show linear dominance | 2 | Contradicted | Major | High |
| C-07 | Linear MC rules out impurity scattering | 2 | Contradicted | Major | High |
| C-08 | Larger linear coefficient at higher density rules out impurity model | 2 | Unsupported | Major | Medium |
| C-09 | Linear MC is a signature of the anomaly in the lowest Landau level | 3 | Unsupported | Critical | Medium |
| D-01 | MR reverses from negative to positive | 2 | Supported | none | High |
| D-02 | Misalignment cannot explain the upturn | 2 | Cannot Evaluate | Minor | Low |
| D-03 | Upturn is not an SdH effect | 2 | Supported | none | Medium |
| D-04 | Model gaps the lowest level by a CDW between opposite-chirality valleys | 2 | Unsupported | Major | Medium |
| D-05 | Experimental data captured by the model | 2 | Unsupported | Major | Medium |
| D-06 | Metallic to insulating temperature dependence | 2 | Supported | none | High |
| D-07 | Exponential law reproduces the positive MR | 2 | Partially Supported | Major | High |
| D-08 | Reversal points to a field-induced collective state | 3 | Partially Supported | Major | Medium |
| D-09 | No sign of magnetic freeze-out | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Quadratic-to-linear crossover observed | 3 | Partially Supported | Major | Medium |
| E-02 | Platform for device applications | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Hirayama, R. Okugawa, S. Ishibashi, S. Murakami, T. Miyake, Weyl node and spin texture in trigonal tellurium and selenium, Phys. Rev. Lett. 114, 206401 (2015) | full_text | confirmed |
| C-002 | K. Akiba et al., Magnetotransport properties of tellurium under extreme conditions, Phys. Rev. B 101, 245111 (2020) | full_text | confirmed |
| C-003 | P. Goswami, J. H. Pixley, S. Das Sarma, Axial anomaly and longitudinal magnetoresistance of a generic three-dimensional metal, Phys. Rev. B 92, 075205 (2015) | full_text | confirmed |
| C-004 | S. Li, H.-Z. Lu, X. C. Xie, Impurity and dispersion effects on the linear magnetoresistance in the quantum limit, Phys. Rev. B 107, 235202 (2023) | full_text | confirmed |
| C-005 | M.-X. Deng et al., Quantum oscillations of the positive longitudinal magnetoconductivity, Phys. Rev. Lett. 122, 036601 (2019) | full_text | confirmed |
| C-006 | Q. Li et al., Chiral magnetic effect in ZrTe5, Nat. Phys. 12, 550 (2016) | full_text | confirmed |
| C-007 | N. P. Ong, S. Liang, Experimental signatures of the chiral anomaly in Dirac-Weyl semimetals, Nat. Rev. Phys. 3, 394 (2021) | full_text | confirmed |
| C-008 | R. D. dos Reis et al., On the search for the chiral anomaly in Weyl semimetals: the negative longitudinal magnetoresistance, New J. Phys. 18, 085006 (2016) | full_text | confirmed |
| C-009 | N. Tang et al., Phonon-scattering-induced linear magnetoresistance in the quantum limit up to room temperature, Nat. Commun. 17 (2026) | full_text | confirmed |
| C-010 | N. Zhang et al., Magnetotransport signatures of Weyl physics and discrete scale invariance in the elemental semiconductor tellurium, PNAS 117, 11337 (2020) | abstract | confirmed |
| C-011 | C.-H. Yin et al., Evolution of magnetotransport properties of Weyl semiconductor Te crystals with different Fermi energy, Phys. Rev. B 108, 195121 (2023) | abstract | confirmed |
| C-012 | V. Celli, N. D. Mermin, Ground state of an electron gas in a magnetic field, Phys. Rev. 140, A839 (1965) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary information (Figs. S1-S9, Tables S1-S3, Notes 1.1-1.3 and 2) was not read: the host static-content.springer.com was refused by network policy. The journal's peer-review file was deliberately not opened.
- [27], [32] and [61] were read in abstract only; [33], [44], [59], [60] and the background references were not read.
- Several sources were read as arXiv preprints, in the passages relevant here.
- Zenodo rate limits left the source files of Figs. 1H, 2B, 3B and 3F not downloaded; statements about B2-14's curves rest on the figure.
- The refits are this review's own and use sigma = 1/rho; the authors' windows were read from the dashed and dotted curves in the figures, to about 0.5 T, and their conductivity conversion is not stated.
- The published article was compared with v2 only in the passages read.
