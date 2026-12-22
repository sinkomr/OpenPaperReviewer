# Review of "Phase-inversion Duality in the Percolating Metal-Insulator Transition of a Correlated Oxide"

| | |
|---|---|
| Paper | arXiv:2612.14668v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures resistance and 521 nm reflectivity of a thin VO2 film through the metal-insulator transition and reports that the heating and cooling conductivity curves, plotted against a reflectivity-derived metallic fraction p, are mirror images obeying sigma_heat(p) sigma_cool(1-p) ≈ h. That empirical relation is visible in the data and is interesting. What is built on it is not established. The equality of the two thresholds' sum to one follows algebraically from that same relation; the scaling collapse uses a single h and a threshold pinned by the symmetry, so it cannot test exponents or the order of the transition; a matching conductivity product does not identify the microstructure; and the rate dependence could come from a delay of a few seconds between the two measurement channels.

**In plain language.** The authors heated and cooled a very thin oxide film while watching how well it conducted and how much light it reflected. The two sweeps look like mirror images, which is a real and curious pattern. But several of the deeper conclusions drawn from it repeat the pattern in another form rather than testing it, and one ordinary instrumental effect has not been ruled out.

## 2. What the paper establishes

- Resistance and reflectivity were recorded together over about 3.3 decades of resistance (A-01, A-03, A-06).
- The measured sigma(p) has a heating-cooling gap that grows with sweep rate (A-04; whether that gap is the film's own is open, see I-1), and the two branches obey Eq. 2 to within about ±25% (B-01), with thresholds summing to 0.99-1.01 (B-08); the gap shrinks at low rate (B-03).
- An empirical GEM describes the curves (B-04); classical formulas do not (B-05); the threshold-scaling exponent u = 1/2 is consistent with 2D duality (C-04).
- An uncorrelated resistor network does not reproduce the data (D-01); a patch model shows hysteresis and symmetry (D-06); the solver is benchmarked and finite-size checked (D-07, D-08).
- A 100 nm film does not show the symmetry (E-01), a useful control. Cited prior work on non-Bernoulli behaviour is fairly used (E-03, E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The rate dependence may be a delay between channels (A-05)

From Fig. 1a,b (read at 900 dpi), the resistance loop widens by 2.0-2.2 K between 1 and 15 K/min, the reflectivity loop by only 0.2-0.7 K. A relative delay tau = (half the differential widening)/(rate difference) ≈ 0.8 K / 0.23 K/s ≈ 3.5 s (about 3-4 s) accounts for this. The split pc2 - pc1 read from Fig. 2b is linear in rate, 0.022 + 0.0099 × rate, as a fixed delay predicts, and about the slope expected for that delay (about 0.009 per K/min). A shift of a self-dual quasistatic curve F by ±d keeps F(p-d) F(1-p+d) = h, so the delay would also preserve Eq. 2 and pc1 + pc2 = 1 (exactly for a constant shift in p). The paper notes that rate-dependent loop width is well-known, but that would widen both probes of one film alike. If the hypothesis holds, the measured gap in sigma(p) is mostly not the film's own. This is a hypothesis: it assumes the delay is instrumental or thermal; a real difference between how bulk transport and surface optics follow the transition would look similar. It is falsified if a constant time shift does not remove the rate dependence or if time constants are far below a second.

#### I-2: The scaling collapse does not show criticality or exclude first order (C-01, C-02, C-03)

All 14 curves have h ≈ 4.7e-4 (only slightly rate dependent), so the h powers rescale every curve identically, and each curve passes through (0,1) by the definition of pc. The window |x| ≤ 1 is |p - pc| ≤ 0.052, where the curves are nearly straight in log sigma. The overlap would be the same with any exponents. It therefore does not test t = s = 1.3, criticality, or first-order behaviour; the inset curves separate outside the window. Varying h over decades with pc fitted independently would test it. The smoothness of sigma(p) on a 10 mm sample disfavours a macroscopic jump but not locally abrupt switching [C-005]. C-02 is Critical; C-01 and C-03 are Major, since the smooth curves still support the narrower statement that no macroscopic jump is seen.

### 3.2 Major

#### I-3: The symmetry does not establish the microstructure or lattice conclusions (B-02, B-09, B-10)

The duality theorem says that phase-interchanged media have conductivities whose product is fixed [C-001]; it does not say that a fixed product implies phase-interchanged media. The rule sigma = h^(1-p), with no percolation at all, satisfies Eq. 2 exactly (calculation). With pc defined by sigma = sqrt(h), pc1 + pc2 = 1 is a corollary of Eq. 2, and the GEM fits impose it, so Fig. 2b gives no independent motivation for a square lattice or for matching lattices. Imaging of both branches would settle it. These are Major: the product relation itself (B-01) stands, and the abstract words the lattice picture as an analogy ("as if").

#### I-4: Reflectivity-to-phase-fraction mapping is assumed (A-02)

p is linear in reflectivity by assumption. Every sigma(p) result depends on it. The 100 nm film gives pc = 0.89 by the same procedure, which is hard to reconcile with a volume fraction. Imaging, XRD [C-006] or an optical model would settle it.

#### I-5: The simulations follow the data because they are fitted to it (D-04)

Patches are accepted only if the resistance stays within 3-5% of the measurement, and the branches use mirrored growth rules. The systematic correlated model does not match quantitatively, as the paper says. The snapshots therefore show possible configurations, not evidence for Eq. 2 (D-05, Minor, since the paper says the placement is by trial and error and Eq. 2 rests on the data).

#### I-6: The percolation-theory conclusion is broader than the data (E-05)

What is shown is an empirical duality-like symmetry under the assumed p. Matching lattices, criticality and correlated percolation remain proposals. Novelty was not assessed.

## 4. Minor and cosmetic points

- B-06 (Minor, Contradicted): Bruggeman's 2D formula, and the Maxwell-Garnett host-swapped pair, do obey sigma(p) sigma(1-p) = h.
- B-07: the supplement's p to 1-p step needs a phase-symmetric microstructure.
- D-02: correlations are one of several possible causes.
- D-03 (Cosmetic): "cannot explain any of the results" conflicts with the central point it does reproduce.
- D-05: the fitted network snapshots are not a test of Eq. 2.
- D-09: the Mendelson article could not be opened.
- E-02: two-dimensionality is inferred from the symmetry itself.
- E-06: the data deposit was not opened.
- E-07: the neuromorphic and spinodal outlook is not testable as written.
- h is assumed temperature independent; for an assumed activation energy of 0.15-0.35 eV the insulating conductivity changes 1.9-4.3 times between 330 and 374 K.
- GEM exponent 2.25 and scaling exponent 1.3 are not reconciled. Refs [37] and [39] are identical.

## 6. References

Refs [10] and [12] support their use; [8] and [31] support it in part (images without the Ising analysis; manganite theory). Refs [18] and [97] could not be opened. An uncited XRD study of VO2 phase fraction [C-006] is relevant to the calibration question.

## 7. Methods

Sound: simultaneous recording, structural characterization, solver benchmark and size check, thick-film control. Gaps: channel timing, phase-fraction calibration, tests that depend on the assumed symmetry, inverse fitting, no repeats or uncertainties.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-2):

1. Time constants and a time-shift test on the raw data, plus stop-and-hold ramps.
2. A collapse with h varied over two decades or more and pc fitted independently.
3. Real-space imaging on both branches at matched p and 1-p.
4. Calibration of reflectivity against phase fraction.
5. A forward simulation with a null target.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: rate-dependent hysteresis in sigma(p) | established as plotted (origin open, A-05) |
| A-05: rate dependence reflects nucleation pathways | not established |
| B-01: Eq. 2 between heating and cooling | established |
| B-02: statistically equivalent interchanged microstructures | established in part |
| B-10: transitions on dual lattices | established in part |
| C-01: scaling collapse | established in part |
| C-02: critical percolative transition | not established |
| C-03: first-order percolation ruled out | established in part |
| D-04: simulations reproduce experiments | established in part |
| E-05: percolation-theory results observed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Simultaneous R and reflectivity | 1 | Supported | none | High |
| A-02 | Reflectivity as phase fraction | 2 | Partially Supported | Major | Medium |
| A-03 | Conductivity ratio | 1 | Supported | none | High |
| A-04 | Rate-dependent hysteresis in sigma(p) | 2 | Supported | none | High |
| A-05 | Rate dependence attributed to nucleation pathway | 3 | Unsupported | Critical | Medium |
| A-06 | dc regime | 1 | Supported | none | Medium |
| B-01 | Eq. 2 holds empirically | 2 | Supported | none | Medium |
| B-02 | Microstructure inferred from the product | 3 | Partially Supported | Major | High |
| B-03 | Approach to self-duality | 2 | Supported | none | Medium |
| B-04 | GEM fit over the full range | 2 | Supported | none | Medium |
| B-05 | Classical formulas do not fit | 1 | Supported | none | High |
| B-06 | Symmetry of classical formulas | 1 | Contradicted | Minor | High |
| B-07 | Phase-fraction form of duality | 1 | Partially Supported | Minor | High |
| B-08 | Thresholds sum to one | 2 | Supported | none | High |
| B-09 | Independence of the threshold sum | 2 | Contradicted | Major | High |
| B-10 | Dual-lattice picture | 3 | Partially Supported | Major | High |
| C-01 | What the collapse tests | 2 | Partially Supported | Major | High |
| C-02 | Collapse as evidence of criticality | 3 | Unsupported | Critical | High |
| C-03 | Ruling out first-order percolation | 3 | Partially Supported | Major | Medium |
| C-04 | Scaling at threshold | 1 | Supported | none | High |
| D-01 | Uncorrelated network mismatch | 1 | Supported | none | High |
| D-02 | Correlations as cause | 2 | Partially Supported | Minor | Medium |
| D-03 | 'Cannot explain any' | 1 | Partially Supported | Cosmetic | High |
| D-04 | Simulation reproduces experiment | 2 | Partially Supported | Major | High |
| D-05 | Snapshots as support for Eq. 2 | 2 | Unsupported | Minor | High |
| D-06 | Patch model | 1 | Supported | none | High |
| D-07 | Solver benchmark | 1 | Supported | none | Medium |
| D-08 | Finite size | 1 | Supported | none | Medium |
| D-09 | Mendelson 1997 | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Thick film | 1 | Supported | none | High |
| E-02 | Effective two-dimensionality | 2 | Partially Supported | Minor | Medium |
| E-03 | Prior work on uncorrelated percolation | 1 | Supported | none | Medium |
| E-04 | Prior imaging | 1 | Supported | none | High |
| E-05 | Percolation-theory results observed | 3 | Partially Supported | Major | Medium |
| E-06 | Data availability | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Outlook | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bulgadaev, cond-mat/0303622 | full_text | confirmed |
| C-002 | Grassberger, cond-mat/9808095 | full_text | confirmed |
| C-003 | Qazilbash et al., arXiv:0801.1171 | full_text | confirmed |
| C-004 | Liu et al., arXiv:1502.05426 | full_text | confirmed |
| C-005 | Sharoni et al., arXiv:0803.1190 | full_text | confirmed |
| C-006 | Chang et al., arXiv:0707.4516 | full_text | confirmed |
| C-007 | Burgy et al., cond-mat/0207560 | full_text | confirmed |
| C-008 | Mendelson, Phys. Rev. E 56, 6586 | metadata | unverified |
| C-009 | Rozen et al., Appl. Phys. Lett. 88, 081902 | metadata | unverified |

## Appendix C: Limits of this review

- zenodo.org, APS, PubMed and NSF hosts were blocked or refused; Crossref returned HTTP 429. Raw data were not examined.
- Values were read from figure images; the loop widths carry about ±0.15 K per point.
- Refs [18], [97] and most background references were not opened. Journal notices were not checked.
- Benchmarks for the channel-delay, scaling and inverse-fit checks are the review's own judgement, not a verified source.
