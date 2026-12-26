# Review of "Frequency-Controlled Penetration and Scattering of Driven Particles at Obstacle Lattices"

| | |
|---|---|
| Paper | arXiv:2611.37791v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a magnetically driven 5 µm roller passes into a square lattice of pillars at low rotation frequency and is turned back, or slides along the edge, at high frequency. That observation holds, and the single-pillar scattering distance predicts the lattice threshold well. The proposed cause holds only in part. Particle height is not measured, pillar height is never varied, and the simulated pillar is about 40% taller than the fabricated one, so a lift that exists because the pillars are short, and that sets rsc ∼ f^1/2, is a hypothesis. One lesser statement about sliding (tangential rolling is not suppressed) is contradicted by the paper's own speeds.

**In plain language.** Spinning magnetic beads roll along a surface; spin them faster and they can no longer get between a set of tiny posts. The paper shows this clearly. Its explanation is that the posts push the beads slightly upward so they grip the floor less. That is plausible, but the experiments here never measure the beads' height.

## 2. What the paper establishes

- Penetration at low frequency and scattering at high frequency, with sliding at 45° (D-01), shown by trajectories, a state diagram and movies.
- The single-pillar scattering distance rises with frequency (B-01, B-04) and, compared with half the gap, places the four lattice thresholds correctly or within error (D-02). A continuous wall turns the roller back at a larger distance (D-05).
- Sliding is sustained (E-01); its speed rises with frequency or levels off (E-04); it peaks at an intermediate distance, most clearly for the 11 and 14 µm gaps, and the peak moves outward with the gap (E-06, E-09).
- Rollers moving together slide faster than a lone one, by an amount that grows with frequency, as hydrodynamic coupling predicts (F-02).
- The bead simulation reproduces penetration against scattering (D-06) and shows one particle rising as it meets a pillar (C-07).
- Sound practice: frequency scanned at fixed geometry, several lattice spacings plus a wall, synchronous rotation consistent with the far-field data (A-02), inertia negligible (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The lift mechanism is not measured, and the role of pillar height is not tested (C-01, C-02, C-03, C-04, C-05)

No experiment in this paper reports particle height, and no force is measured or computed. Eq. 5 balances an assumed lift against weight with a coefficient χ and particle density that are never given (an estimate with an assumed density contrast of 200 kg/m³ needs χ ≈ 8). Pillar height is never varied, so "finite height" is not isolated. Two statements used to set aside other explanations are not shown: that the lift vanishes for large obstacles (the preprint of ref. 23 does not say it; the published Letter was not read [C-002]) and that rotation–translation lift on a tall face acts only at short range (refs. 32, 33 as read do not show it [C-004, C-005]). A leading-order estimate with a recalled wall formula, not verified here, gives an upward speed of about 3–9 µm/s for a sphere near a tall wall at closest approach (40 Hz), comparable to sedimentation; it falls to about 0.4 µm/s at the plateau distance. What stands: pillars of this height deflect the roller, a simulated particle rises, and the group's earlier preprint reports vertical motion in lattices. Resolution: z(t) for pillars of several heights.

#### I-2: rsc ∼ f^1/2 is compatible with the data but not singled out (B-05, C-06)

Six frequencies over a factor of 8 give exponents of 0.44 ± 0.05 (my fit of Fig. 2d readings). a + b f^1/2, a + b f and a + b f^1/3 leave residual sums of 0.73, 0.80 and 0.91 µm². The plateaus at 5 and 10 Hz in Fig. 2c coincide. The derivation gives 1/2 only if the lift falls as r⁻²; with the gap as the pressure length it would fall as r⁻³ and give 1/3.

#### I-3: The simulated pillar is not the experimental one (A-04)

"3.2 times the height of the particle" is 16 µm, against 11.5 ± 0.5 µm fabricated. Because height is the proposed cause, this matters. Lubrication is omitted and no resolution benchmark is given.

## 4. Minor and cosmetic points

- Sliding is strongly slowed, although the text says the tangential rolling is not suppressed (E-02). Free rolling (ξ ≈ 0.03, Fig. 2b) is about 19 µm/s at 40 Hz, or 13 µm/s along a 45° edge; Fig. 5b gives 2.9 µm/s. In Movies SM4 and SM5 the approach is about 9–10 times faster than the net motion along the edge. Please reword; the sliding itself stands.
- Figs. 5b and 5d disagree at low frequency: every visible 5 Hz point in 5d is 2.7–3.3 µm/s, the 5 Hz mean in 5b is 1.5 µm/s (E-07). The saturation at high frequency still follows qualitatively. Please state which speed each panel shows.
- The Zenodo DOI in the data statement did not resolve on 2026-12-26 (A-05) [C-009]. Please fix before the data are relied on.
- Ref. 21 says trapped rollers do not orbit; the introduction says they sit at an orbit radius (C-09) [C-001]. The link drawn from ref. 21 to suppressed lift is not in that work (C-08).
- rmin rises from 3.0 to 4.3 µm (B-03); it is set by geometry only in fixed-height simulation (B-07). Fig. 3's "rmin/R" values do not match the experimental scale (B-06).
- Thresholds do not distinguish f* ∼ lp² from a straight line, and the line drawn in Fig. 4b is straight (D-03).
- f^1/2 for d is not established for lp = 11 and 14 µm (D-04).
- P(d) at 5 Hz has two peaks, and its mean appears larger than the value in Fig. 5a (E-05).
- d is not monotonic in θ at 5 Hz (E-03); modulation at 6 and 11 µm is alike (E-08); lp = 11 µm is also pushed past its speed maximum (E-10).
- The collective speed-up is not resolved at 5 Hz (F-01); d for multiple rollers has a flatter trend than for one (F-03).
- The bead-model citation validates a rigid multiblob, not spring-joined beads (A-03). Separation by density is untested (D-07).
- Cosmetic, outside the registry: Fig. 7b's axis reads rsc where d is meant; the torque is written B × m; the simulated field rotates in yz while the experimental one is in xz; four cited separation methods (acoustic, inertial; refs. 6, 9–11) do not use obstacle arrays.

## 6. References

All 36 records exist and match. Ref. 21 contradicts the orbit statement. Ref. 33 does not support the short-range lift statement; ref. 32 as a preprint lacks it. Ref. 23 (preprint) supports a pressure-driven lift and earlier frequency-dependent behaviour. Ref. 30 supports the bead model in part. Ref. 22 supports its use. Ref. 31 could not be read; ref. 34 was read as an abstract only.

## 7. Methods

Tracking and imaging are routine; movies support the trajectories (Topic 1). Height is not measured (Topic 2). Height and density are not varied, though the wall is a useful limit (Topic 3). Fit ranges are short (Topic 4). Simulations are qualitative (Topic 5). Magnetic interactions are not addressed, though the frequency dependence argues against them as the source of the speed-up (Topic 6). The data DOI does not resolve and no code is given (Topic 7). Numbers of particles and the meaning of error bars are not stated.

## 8. What would settle the open questions

Smallest set for the mechanism (there are no Critical findings; this addresses I-1 to I-3):

1. z(t) and r(t) at a single pillar for several frequencies.
2. The same for at least three pillar heights, with simulations at the fabricated heights and the vertical force against r.

Then:

3. rsc(f) over a wider range with several particles and fitted exponent.
4. Rollers of two densities at equal size.
5. Recompute vsc(f) from P(d|f) and v(d|f) with one speed definition.
6. Optionally, multiple rollers on a bare substrate and speed against neighbour spacing.
7. Publish the data deposit, with definitions, n and error types.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: penetrate at low f, scatter and slide at high f | established |
| D-02: barrier when rsc is large against the spacing | established |
| B-05: rsc ∼ f^1/2 | established in part |
| C-01: lift competing with buoyant weight | established in part |
| C-02: finite pillar height generates the lift | established in part |
| C-05: vertical displacement weakens coupling and sets rsc | established in part |
| E-06: non-monotonic speed against distance | established |
| F-02: coupled rollers move faster | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reynolds number | 1 | Supported | none | High |
| A-02 | Synchronous rotation | 1 | Supported | none | Medium |
| A-03 | Bead-model accuracy | 1 | Partially Supported | Minor | Medium |
| A-04 | Simulations represent the experiment | 2 | Partially Supported | Major | High |
| A-05 | Data openly available | 1 | Contradicted | Minor | High |
| B-01 | Relaxation to a scattering distance | 1 | Supported | none | High |
| B-02 | Transient reversal | 1 | Supported | none | Medium |
| B-03 | Weak frequency dependence of rmin | 1 | Partially Supported | Minor | High |
| B-04 | rsc increases with f | 1 | Supported | none | High |
| B-05 | rsc ∼ f^1/2 | 2 | Partially Supported | Major | High |
| B-06 | Collapse in fixed-height simulations | 1 | Partially Supported | Minor | Medium |
| B-07 | rmin set by height and geometry only | 2 | Partially Supported | Minor | Medium |
| C-01 | A lift competing with weight | 2 | Partially Supported | Major | Medium |
| C-02 | Finite obstacle height causes the lift | 3 | Partially Supported | Major | Medium |
| C-03 | Lift absent in the large-obstacle limit, citing ref. 23 | 2 | Unsupported | Major | Medium |
| C-04 | Coupling lift acts only at short distances | 2 | Unsupported | Major | Medium |
| C-05 | Vertical displacement weakens coupling and sets rsc | 2 | Partially Supported | Major | Medium |
| C-06 | Square root follows from the assumed scalings | 2 | Partially Supported | Major | High |
| C-07 | Simulation shows rise and retreat | 1 | Supported | none | Medium |
| C-08 | Asymmetry suppressed for large obstacles | 2 | Unsupported | Minor | High |
| C-09 | Ref. 21: trapping at an orbit radius | 1 | Contradicted | Minor | High |
| D-01 | Penetrate at low f, scatter and slide at high f | 2 | Supported | none | High |
| D-02 | Barrier when rsc is large against the spacing | 2 | Supported | none | Medium |
| D-03 | f* ∼ lp² | 2 | Partially Supported | Minor | High |
| D-04 | Same f^1/2 for all spacings | 2 | Partially Supported | Minor | High |
| D-05 | Wall gives larger d | 1 | Supported | none | High |
| D-06 | Simulation reproduces the contrast | 1 | Supported | none | Medium |
| D-07 | Separation by density | 2 | Unsupported | Minor | Medium |
| E-01 | Sustained sliding | 1 | Supported | none | High |
| E-02 | Tangential rolling not suppressed | 2 | Contradicted | Minor | Medium |
| E-03 | Angle dependence | 1 | Partially Supported | Minor | High |
| E-04 | Speed rises or saturates with f | 1 | Supported | none | Medium |
| E-05 | P(d) shifts and broadens | 1 | Partially Supported | Minor | Medium |
| E-06 | Non-monotonic v(d) | 2 | Supported | none | Medium |
| E-07 | v(d) explains saturation | 2 | Partially Supported | Minor | Medium |
| E-08 | Angular modulation grows with lp | 1 | Partially Supported | Minor | Medium |
| E-09 | Maximum shifts with lp | 1 | Supported | none | Medium |
| E-10 | Which lattices are pushed past the maximum | 2 | Partially Supported | Minor | Medium |
| F-01 | Faster in company at all frequencies | 1 | Partially Supported | Minor | High |
| F-02 | Hydrodynamic coupling speeds up rollers | 2 | Supported | none | Medium |
| F-03 | d comparable | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. B. van der Wee et al., A simple catch: Fluctuations enable hydrodynamic trapping of microrollers by obstacles, Sci. Adv. 9, eade0320 (2023) | full_text | confirmed |
| C-002 | G. Geva et al., Rolling, sliding, and trapping of driven particles in square obstacle lattices, Phys. Rev. Research 7, L042035 (2025) | full_text | confirmed |
| C-003 | P. Magrinya et al., Rolling vesicles: From confined rotational flows to surface-enabled motion, PNAS 122, e2424236122 (2025) | full_text | confirmed |
| C-004 | B. Delmotte, Hydrodynamically bound states of a pair of microrollers: A dynamical system insight, Phys. Rev. Fluids 4, 044302 (2019) | full_text | confirmed |
| C-005 | H. Gao et al., Dynamics of a microroller under confinement, arXiv:2607.14053 (2026) | full_text | confirmed |
| C-006 | F. Balboa Usabiaga et al., Hydrodynamics of suspensions of passive and active rigid particles: a rigid multiblob approach, CAMCoS 11, 217 (2016) | full_text | confirmed |
| C-007 | A. J. Goldman, R. G. Cox, H. Brenner, Slow viscous motion of a sphere parallel to a plane wall—I, Chem. Eng. Sci. 22, 637 (1967) | metadata | unverified |
| C-008 | T. Yang et al., Microwheels on microroads: Enhanced translation on topographic surfaces, Sci. Robot. 4, eaaw9525 (2019) | abstract | confirmed |
| C-009 | DOI handle lookup for 10.5281/zenodo.24563305, doi.org handle API (checked 2026-12-26) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. 23 was read only as arXiv v1 (published version returned 403; its supplement was not read). Refs. 22, 30 and 32 were read as preprints. Ref. 31 was not read; ref. 34 as an abstract. Refs. 35 and 36 were not read.
- Plotted values were read from 300 dpi renders; the fits and ratios inherit about ±0.2 µm and ±0.1 µm/s.
- Movie speeds come from the drawn trajectory traces; the frequencies of SM4 and SM5 are not stated.
- The wall-lift and magnetic-dipole figures are estimates with assumed density and susceptibility and a recalled wall formula.
- The underlying data could not be retrieved.
