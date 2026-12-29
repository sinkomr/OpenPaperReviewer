# Review of "Shape and friction govern clogging through local rigidity"

| | |
|---|---|
| Paper | arXiv:2611.36606v1 |
| Notices on the paper | none found on https://arxiv.org/abs/2611.36606v1 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes that granular clogging is set by how many particles are needed to make a spanning arch rigid: about n^2 for an arch of n freely rolling grains, and n when sliding and rolling are blocked. The constraint counting for a bare arch is correct, the blocked-case result ncluster = n holds in the simulations, and avalanche statistics clearly differ with shape and friction. The broader conclusion holds only in a narrower form. The main reason is that the quantitative bridge is weaker than worded: the quadratic cluster growth depends partly on joining clogged and flowing configurations, the low exponents at high friction are what a start-up transient alone would give (as the supplement itself says), and the rigidity analysis is run only on circular discs at two friction limits.

**In plain language.** Grains flowing through a narrow opening sometimes jam. The authors argue that jamming depends on how many grains must lock together to hold up the arch. That is a sensible and partly supported idea for round grains in computer models. It has not yet been shown for the odd-shaped grains, or to be the thing that controls how often jams happen.

## 2. What the paper establishes

- A single arch of n frictional discs that can roll is floppy, and one that can neither slide nor roll is rigid (D-01, D-02; recomputed). In the simulations the minimal rigid cluster equals n in the blocked case (D-04).
- Measured microfluidic crosses depend much more weakly on w/d than measured disks or literature discs (A-02), and shapes and friction levels give visibly different avalanche statistics (A-06, B-01). The disk points are compatible with the squared law over a short range (A-01).
- The average arch size grows linearly with w/d in the simulations (C-04).
- Minimal clusters are reproducible under different removal orders to about 5% (D-07).
- Methods done well: particles of chosen shape made in situ; videos supplied; full molecular-dynamics parameters; polydisperse packings for the pebble game; several hopper angles; the supplement states the transient regime and the clog/flow sampling bias and plots all cluster data (Fig. S4b).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quadratic cluster growth depends on which configurations are kept (D-05, E-02)

Fig. 4b uses clogged configurations for n ≤ 8 and flowing ones for n ≥ 7. From values read off the plots, clog averages for n = 4 to 8 grow with a power of about 1.6 (1.75 from n = 3), and the clog averages shown only in Fig. S4b (31, 37, 44, 47 for n of about 9 to 13) grow about linearly (power about 1.1). Flow averages from n = 7 give about 1.9, with large scatter, and about 1.6 if the plotted n = 6 point is included. At n = 7 and 8 flow values are about 1.9 times the clog values, so switching sets adds a step. The supplement's sampling-bias argument is reasonable, but the choice of cut is not tested. The established statement is that clusters grow faster than n when rolling is free, over about one decade. The abstract also extends the quadratic law to grains free to "slide or roll"; the pebble game is run only with sliding blocked (by constraint count the two cases are alike, but no free-sliding network was analysed).

![Minimal cluster size against arch size, all data](figures/figS4b.png)

*Open blue circles (clog averages) fall increasingly below the quadratic dashed line above n of about 6; green (flow) averages sit about two to four times higher from n = 7. From Fig. S4(b) of Tampier et al., arXiv:2611.36606v1; arXiv non-exclusive distribution licence; cropped to panel (b) for comment.*

**Resolve by:** fitted exponents for each data set over its full range, several cuts, and pebble-game runs with low sliding friction and blocked rolling.

#### I-2: Low exponents at high friction are not yet clogging exponents (B-02)

Supplement S1 says that at large friction arches form at flow onset, so the avalanche is the initial population below the arch, <s> ~ (w/d)^2, and fitted alpha is unreliable. A calculation with only that transient (<s> = C (w/d)^2, C = 0.6 to 1, w/d = 3.2 to 7.7) gives a fitted alpha of 0.6 to 0.7 and about the range of ln(<s>+1) seen there in Fig. 2b. The plateau near 0.75 in Figs. 2c and 5 therefore cannot support "α ≲ 1", although the paper flags the bias and still states the crossover. The decrease of alpha from 2 at intermediate rolling friction survives.

**Resolve by:** steady-state data at high friction.

#### I-3: Control of clogging by rigidity is inferred from matching scalings in discs (E-01, E-03, E-04)

The evidence is that minimal cluster size and arch probability have similar powers of n at two friction limits. The arrest probability is not plotted against cluster size, intermediate friction is not analysed (the Methods say why), and no gear, cross or experimental contact network is analysed. The n^2 argument is a heuristic that geometric self-similarity would also give. The established statement is that constraint counting offers a consistent account for discs and a hypothesis for shapes.

**Resolve by:** a test of -ln pn against ncluster across several friction values and shapes, ideally predicting a case before simulating it.

## 4. Minor and cosmetic points

- A-03: the plotted binomial errors cannot be reproduced from about 30 clogs per point under either reading of the caption (half-bars up to about 1.4 for disks, against at most 0.18 if the trials are particles; if the trials are clogs, the largest cross point should have about 2.7, not 0.35). The clog counts and formula are needed; disks and crosses still differ by more than the bars.
- B-03: the quoted exponents assume no additive constant in ln(<s>+1). For experimental crosses an unweighted refit gives 1.55 ± 0.36, a weighted one 1.2, and with a free constant both alpha = 1.1 and 2 fit (chi-square about 3.5 and 5.8, four degrees of freedom). Simulated crosses and six-lobed gears stay sublinear.
- C-02: the n^2 and n trends appear above n of about 7, over narrow ranges without fitted uncertainties.
- A-04 (Contradicted, Minor): listed sizes (d = 270-379 um; a = 100, 200 um) cannot give the cross points near (w/d)^2 = 7 and 24; Videos S1 and S2 show d = 257 um and a = 120 um.
- A-05: three-lobed gears cover too short a range to distinguish alpha = 1 from 2.
- A-07: the cited slower-than-exponential growth for rods and polygons could not be checked in the full sources.
- B-04: the sliding/rolling collapse is meaningful in the crossover; equal thresholds do not make the two cases mechanically identical.
- C-01, C-03, C-05: experimental crosses have only snapshots; three-lobed data span n = 3-5; collapse in n holds only well above w/d.
- D-03, D-06: the n^2 argument rests on stated assumptions; hopper-angle data are scattered and unfitted.
- E-06: the 3D extension is an untested analogy.
- E-07 (Contradicted): the cited Chubynsky-Thorpe paper presents pebble games for 3D networks [C-002].
- E-08: effects of deformability, dilution and inertia are speculation.
- Cosmetic: the Fig. 1 caption says literature squares are white squares, while the figure draws stars; Supplement S3 text says mu_r = 1 where Fig. S3 shows 10; Methods and main text use separate reference numbering.

## 6. References

48 DOI records were checked: no retraction or correction notice; [9] (year) and [23] (first-author spelling) flagged as minor mismatches. Thomas and Durian [26] supports the microstate model and exponent but not the rigidity route. Chubynsky and Thorpe [49] does not support, and contradicts, the 2D-only remark. Shundyak et al. [42] supports the isostaticity concept for static packings, not the assumption about flowing bulk. Hoggarth et al. [21] and Montero et al. [27] support their uses (read as preprints). Goldberg et al. [28], Ashour et al. [29], Gella et al. [30] and Janda et al. [17] were read as abstracts only.

## 7. Methods

In situ particle fabrication and the simulation set-ups are clearly described. Gaps: clog counts and sizes per experimental point; transient-dominated runs used in fits; exponent fits without prefactor, range or weights; clog/flow selection untested; minimal clusters are irreducible rather than proven smallest; no data or code statement.

## 8. What would settle the open questions

1. Cluster-size exponents for clog-only and flow-only data, all points, several cuts (smallest set for I-1).
2. Refit all alpha with a free prefactor on steady-state data only (I-2, B-03).
3. -ln pn against ncluster at intermediate friction and on non-circular contact networks (I-3).
4. Per-point table of experimental sizes, clogs and particles, with the error formula (A-03, A-04).
5. Data and pebble-game code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: arrest probability controlled by rigid-cluster size | established in part |
| D-05: minimal cluster quadratic when rolling is free | established in part |
| D-04: linear when sliding and rolling blocked | established |
| E-02: quadratic when free to slide or roll | established in part |
| E-03: shape and friction set the minimal cluster | established in part |
| E-04: foundation for the law and its breakdown | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Disks compatible with squared scaling | 1 | Supported | none | Medium |
| A-02 | Crosses depend more weakly on w/d | 2 | Supported | none | High |
| A-03 | About 30 clogs per point | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Listed particle sizes | 1 | Contradicted | Minor | High |
| A-05 | Gear linear; crosses sublinear | 2 | Partially Supported | Minor | Medium |
| A-06 | Shape-dependent deviation | 2 | Supported | none | Medium |
| A-07 | Cited breakdown for polygons, rods | 1 | Cannot Evaluate | Minor | Low |
| B-01 | High-friction curves deviate | 2 | Supported | none | High |
| B-02 | alpha from 2 to 1 or less | 2 | Partially Supported | Major | High |
| B-03 | alpha 2.1 to 1.1 by shape | 2 | Partially Supported | Minor | Medium |
| B-04 | Sliding/rolling collapse | 2 | Partially Supported | Minor | Medium |
| C-01 | Large arches for constrained grains | 1 | Partially Supported | Minor | Medium |
| C-02 | -ln pn ~ n^2 and ~ n | 2 | Partially Supported | Minor | Medium |
| C-03 | Gear arch scalings | 2 | Partially Supported | Minor | High |
| C-04 | <n> linear in w/d | 1 | Supported | none | Medium |
| C-05 | n controls more than w/d | 2 | Partially Supported | Minor | Medium |
| D-01 | Rolling arch is floppy | 1 | Supported | none | High |
| D-02 | Blocked arch is rigid | 1 | Supported | none | High |
| D-03 | n^2 scaling argument | 2 | Partially Supported | Minor | Medium |
| D-04 | ncluster = n when blocked | 1 | Supported | none | High |
| D-05 | ncluster ~ n^2 when rolling free | 2 | Partially Supported | Major | Medium |
| D-06 | Independent of hopper angle | 2 | Partially Supported | Minor | Medium |
| D-07 | Robust to removal order | 1 | Supported | none | High |
| E-01 | Rigid cluster size controls arrest | 3 | Partially Supported | Major | Medium |
| E-02 | Quadratic if sliding or rolling free | 2 | Partially Supported | Major | Medium |
| E-03 | Shape and friction set cluster size | 2 | Partially Supported | Major | High |
| E-04 | Foundation for the empirical law | 3 | Partially Supported | Major | Medium |
| E-05 | No prior framework | 2 | Supported | none | Low |
| E-06 | n^3 in 3D | 2 | Partially Supported | Minor | Medium |
| E-07 | Pebble game only in 2D | 1 | Contradicted | Minor | High |
| E-08 | Broader implications | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. C. Thomas and D. J. Durian, Fraction of Clogging Configurations Sampled by Granular Hopper Flow, Physical Review Letters 114, 178001 (2015) | full_text | confirmed |
| C-002 | M. V. Chubynsky and M. F. Thorpe, Algorithms for three-dimensional rigidity analysis and a first-order percolation transition, Physical Review E 76, 041135 (2007) | full_text | confirmed |
| C-003 | K. Shundyak, M. van Hecke and W. van Saarloos, Force mobilization and generalized isostaticity in jammed packings of frictional grains, Physical Review E 75, 010301 (2007) | full_text | confirmed |
| C-004 | J. Hoggarth, P. E. Illing, E. R. Weeks and K. Dalnoki-Veress, Clogging of Cohesive Particles in a Two-Dimensional Hopper, Physical Review Letters 136, 088201 (2026) | full_text | confirmed |
| C-005 | E. Goldberg, C. M. Carlevaro and L. A. Pugnaloni, Clogging in two-dimensions: effect of particle shape, Journal of Statistical Mechanics 2018, 113201 (2018) | abstract | confirmed |
| C-006 | A. Ashour, S. Wegner, T. Trittel, T. Börzsönyi and R. Stannarius, Outflow and clogging of shape-anisotropic grains in hoppers with small apertures, Soft Matter 13, 402 (2017) | abstract | confirmed |
| C-007 | J. Montero, L. A. Pugnaloni and R. Kozlowski, Dimensional analysis for clogging of grains in two and three dimensions, Physical Review E 112, 065411 (2025) | full_text | confirmed |
| C-008 | A. Janda, I. Zuriguel, A. Garcimartín, L. A. Pugnaloni and D. Maza, Jamming and critical outlet size in the discharge of a two-dimensional silo, Europhysics Letters 84, 44002 (2008) | abstract | confirmed |
| C-009 | D. Gella, I. Zuriguel and D. Maza, Decoupling Geometrical and Kinematic Contributions to the Silo Clogging Process, Physical Review Letters 121, 138001 (2018) | abstract | confirmed |
| C-010 | K. To, P.-Y. Lai and H. K. Pak, Jamming of Granular Flow in a Two-Dimensional Hopper, Physical Review Letters 86, 71 (2001) | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from plots; refits are approximate and use those readings. No raw data are available.
- [28], [29], [30], [17] and To et al. were read as abstracts: repository hosts in Spain and Argentina were refused by the session's network settings, and a publisher page returned no text.
- [21], [27], [26], [42], [49] were read as arXiv versions; published versions were not opened.
- References [1]-[20] and [22]-[48] outside the reading list were checked for record only. [11] was not checked.
- Only frames of Videos S1 and S2 were viewed; S3-S5 were downloaded but not analysed.
- The simulations were not rerun.
