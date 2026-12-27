# Review of "Ultraslow vorticity modes in colloidal fluids"

| | |
|---|---|
| Paper | arXiv:2611.27172v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not available (reference [21] prints "[URL]", and the arXiv listing has no ancillary files).

## 1. Summary

The paper uses confocal tracking of 2.2 um PMMA spheres to build the average tracer velocity field around a particle that moved a given distance during a time window t, and takes its curl. The structured flow and its linear dependence on the source speed are shown. The headline reading, a long-lived vorticity sustained by hydrodynamic memory, is not. The most important reason: source motion and response are averaged over the same window and divided by t, so no time passes between forcing and response. Ordinary instantaneous Stokes coupling then gives a decay near t^-1, and the single-particle statistics or position noise could account for the remaining difference from -1. The model comparison also fails on absolute size and on the dependence on distance.

**In plain language.** The experiment shows that when one tiny suspended particle moves, its neighbours tend to be dragged along in a swirling pattern. That is expected. The paper says the swirl lingers for seconds, but the way it was measured would make it look long-lasting even if it vanished at once. Some printed numbers also disagree with each other.

## 2. What the paper establishes

- A conditional flow field was reconstructed (A-01), with positive pair correlations reaching 10 sigma and decaying roughly as 1/r (A-02, A-03).
- The field resembles a Stokeslet (A-05) and has the two-lobed vorticity expected beside a moving source (B-01).
- At t = 0.93 s the conditional vorticity is linear in the source speed (B-05), and particle motion drives coupled flows (B-06).
- Equation 6 follows from Equation 5 (C-02).
- The processing (rotation, binning, symmetrization) is described clearly enough to follow.

## 3. Main problems

### 3.1 Critical

#### I-1: The slow decay does not show persistence or memory (B-08, B-03, B-04, E-01, E-02, E-03)

The quantity is <u_tracer(t0, t) | source displacement over [t0, t0+t]>, with u = displacement/t (p. 7). For jointly Gaussian displacements its value is [D12(r,t)/M(t)] d/t, where D12 is the pair cross-covariance, M the one-axis mean-squared displacement and d the fixed source displacement. Memoryless coupling (D12 ~ t, M ~ t) gives t^-1, already far slower than t^-3/2. With the paper's own M ~ t^0.86, and D12 ~ t, it gives t^-0.86. The viscous diffusion time over 1.6 sigma is about 12 us, against lags of 0.05 to 2.3 s. So the lags are averaging windows, not times after a disturbance. The Langevin control removes all coupling and cannot separate the two readings. The decisive test is a correlation between non-overlapping windows.

The t^-3/2 line in Fig. 3(a) is the decay of a Stokeslet after its forcing stops (an impulse would give t^-5/2). That is a different quantity from a same-window average, so the contrast with it shows nothing about how vorticity relaxes. The authors might reply that -0.8 also differs from the memoryless -1; I-4 gives an ordinary way to get that difference, which the paper does not exclude.

#### I-2: The model does not reproduce the spatial dependence (C-03)

Equation 7 requires omega ~ r^-2.4, a factor 4.2 between 1.6 and 2.9 sigma. Fig. 3(a) shows 1.9 to 2.2 at every lag (exponent about 1.2) and Fig. 3(b) a factor 2.4 (exponent about 1.5). Supplemental Fig. S4, cited for the agreement, was not available. Averaging vorticity magnitudes could flatten the measured profile; the paper does not discuss this.

### 3.2 Major

#### I-3: The model matches the time dependence only as a free-level power law (C-01)

Equation 7 with H = 0.40, nu = 7.4e-6 m^2/s, sigma = 2.2 um and a 0.125 sigma displacement gives 0.30 s^-1 at 1.6 sigma and 0.93 s; the figure shows 0.0107 (28 times less). At 2.9 sigma the factor is 13. The dashed lines in Fig. 3(a) carry their own levels. The leading term of the model also rests on the fBM velocity extrapolated to microseconds.

#### I-4: A single t^-0.8 law and its origin in subdiffusion are not established (B-02, C-04)

Digitized from Fig. 3(a), the 1.6 sigma slope is about -0.68 below 0.33 s and -1.02 above 0.46 s (late-time uncertainty 0.15). The form k d/(t + tau), expected if a position error adds a constant to the MSD, fits both radii with tau = 0.052 to 0.058 s and a much lower chi^2 than t^-0.8 at 1.6 sigma, with one more free parameter (at 2.9 sigma both fit; error bars read by eye). That tau would correspond to an error of about 50 nm. This is a hypothesis; a measured error far below it would rule it out. The MSD behind H = 0.43 is not shown, and no error correction is described [C-001].

#### I-5: The fitted viscosity is not physical support (C-05)

It is 7.4 times the paper's own estimate and varies with r. The level of Eq. 7 goes as nu^0.2, so nu is very weakly constrained.

#### I-6: The basis given for anti-persistence does not support it (C-06, C-07)

Hydrodynamic memory colors and anticorrelates the thermal force, but a free sphere's velocity correlations from it are positive [C-004, C-005]. The simulation cited as [20] has no hydrodynamics [C-006], and [31] obtains negative correlations from an added exponential kernel [C-007, abstract only].

#### I-7: A model class is ruled out without being tested (E-05)

The only simulation control removes hydrodynamic coupling altogether. Brownian dynamics with instantaneous pair coupling is delta-correlated and Markovian and gives a conditional field of the same spatial form, decaying as t^-1 when pair and single-particle displacements grow alike. Whether the measured departure from t^-1 needs memory is open (I-4).

## 4. Minor and cosmetic points

- A-04: the velocity correlations plotted in Fig. 1(b) exceed what single-particle motion allows (|<u_i u_j>| cannot exceed <u^2>). At t = 4.67 s the paper's D0 gives <u^2> = 0.0043 sigma^2/s^2 (Fig. 3b implies about 0.005), while the main panel shows 0.12 to 1.2; the 3D inset exceeds its bound about sevenfold. The lag, unit or normalization is probably other than stated. Conclusions drawn from the sign and shape are unaffected, but the authors should correct the panel.
- D-03: 4648 spheres of diameter sigma in a box of side 60 sigma fill Phi = 0.011, not the stated 0.12.
- A-06: (sigma/r)^2 is 0.39 at 1.6 sigma, not negligible; the vorticity is probably less affected than the velocity.
- B-07, D-01, D-02, D-04: evidence only in the unavailable supplement.
- E-04: earlier work resolved the vortex flow around a bead from pair correlations [C-003]; it is not cited.
- E-06: the Stokes-Einstein implication is speculative.
- Reference [21] prints "[URL]"; reference [25] is dated 2016, the record says 2015 [C-009].

## 6. References

[16] supports hydrodynamic memory, not free-particle anti-persistence. [20] and [31] do not support the sentences they are cited for on anti-persistence ([31] read as abstract only). [13] supports its use (abstract). [25] supports the fBM covariance, not a memory kernel.

## 7. Methods

The imaging approach and field construction are reasonable and described. Missing: localization error, counts of movies and pairs, exponent uncertainties, fit procedure, data and code. The second density is a useful check but its data were not available. The null simulation tests coupling, not memory.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Correlate tracer velocity in a later window with the source displacement in an earlier one (I-1).
2. Analyze Stokesian or Rotne-Prager dynamics, with no fluid memory, identically, at the correct density (I-1, I-7, D-03).
3. Overlay Eq. 7 with fixed constants on data at several radii (I-2, I-3).
4. Measure the position error on immobilized particles and correct the MSD (I-4).
5. State the definition and lag behind Fig. 1(b) and plot <u^2> with it (A-04).
6. Release trajectories, code and the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: conditional response reconstructed | established |
| B-01: spatially structured vorticity | established |
| B-08: decays far more slowly than unsteady Stokes predicts | not established |
| B-02: power law t^-0.8 | established in part |
| B-03: contrast with t^-3/2 | not established |
| B-04: sustained by thermal fluctuations | not established |
| B-05: linear in source speed | established |
| C-01: model reproduces temporal decay | established in part |
| C-03: model reproduces spatial decay | contradicted |
| C-04: H = 0.43 from MSD | not established |
| E-01: field-level hydrodynamic memory | not established |
| E-02: mechanism of the decay | not established |
| E-03: lifetime far beyond tau_p | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | conditional-response reconstruction | 1 | Supported | none | High |
| A-02 | positive correlations show entrainment | 1 | Supported | none | Medium |
| A-03 | algebraic decay with r | 1 | Supported | none | High |
| A-04 | magnitude of the velocity correlations | 1 | Contradicted | Minor | Medium |
| A-05 | flow resembles a Stokeslet | 1 | Supported | none | Medium |
| A-06 | Faxén corrections negligible | 1 | Partially Supported | Minor | Medium |
| B-01 | spatially structured vorticity field | 2 | Supported | none | High |
| B-02 | power law t^-0.8 | 2 | Partially Supported | Major | Medium |
| B-03 | comparison with t^-3/2 | 2 | Unsupported | Critical | High |
| B-04 | vorticity sustained by thermal fluctuations | 3 | Unsupported | Critical | High |
| B-05 | vorticity linear in source velocity | 1 | Supported | none | High |
| B-06 | particle motion generates coupled flows | 1 | Supported | none | High |
| B-07 | robustness by subsampling | 1 | Cannot Evaluate | Minor | High |
| B-08 | decay slower than unsteady Stokes predicts | 3 | Unsupported | Critical | High |
| C-01 | model reproduces the temporal decay | 3 | Partially Supported | Major | High |
| C-02 | long-time asymptote of Eq. 5 | 2 | Supported | none | High |
| C-03 | model reproduces the spatial decay | 3 | Contradicted | Critical | Medium |
| C-04 | H = 0.43 from the MSD | 2 | Cannot Evaluate | Major | Medium |
| C-05 | fitted effective viscosity | 2 | Contradicted | Major | Medium |
| C-06 | isolated colloids are anti-persistent | 2 | Contradicted | Major | High |
| C-07 | anti-persistent hydrodynamic memory is classic | 2 | Unsupported | Major | Medium |
| D-01 | replication at Phi = 0.08 | 1 | Cannot Evaluate | Minor | High |
| D-02 | no vortical response without coupling | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | simulation box and density | 1 | Contradicted | Minor | High |
| D-04 | Brownian motion alone insufficient | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | field-level manifestation of hydrodynamic memory | 3 | Unsupported | Critical | High |
| E-02 | mechanism of the ultraslow decay | 3 | Unsupported | Critical | High |
| E-03 | lifetime extended far beyond tau_p | 3 | Unsupported | Critical | High |
| E-04 | solvent vorticity has remained invisible | 2 | Partially Supported | Minor | Medium |
| E-05 | beyond delta-correlated or Markovian models | 3 | Unsupported | Major | High |
| E-06 | implications for Stokes-Einstein | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Savin and Doyle 2005 | full_text | confirmed |
| C-002 | Crocker et al. 2000 | abstract | confirmed |
| C-003 | Atakhorrami et al. 2005 | abstract | confirmed |
| C-004 | Franosch et al. 2011 | full_text | confirmed |
| C-005 | Lukić et al. 2005 | abstract | confirmed |
| C-006 | Mandal et al. 2019 | full_text | confirmed |
| C-007 | Viñales et al. 2020 | abstract | confirmed |
| C-008 | Keblinski and Thomin 2006 | abstract | confirmed |
| C-009 | Delorme and Wiese 2015 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary notes, figures S1-S11 and videos were not available.
- Raw data and code were not available. Figure values were digitized from the arXiv PDF; error bars used in fits were read by eye.
- Franosch, Mandal and Delorme were read as arXiv versions. Crocker, Atakhorrami, Lukić, Viñales and Keblinski were read as abstracts only (open copies not found or hosts not reachable).
- Other references of the paper were checked as records only, or not at all (books, thesis).
- The order-of-magnitude viscous time and the Gaussian-regression argument are this review's calculations.
