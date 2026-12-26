# Methods deep-dive

## Topic 1: point contacts and their regime

**What the paper does.** Ag-paste contacts on unpolished facets; spectroscopic character argued from high-bias tails, Γ < Δ and temperature-independent Z (p.2–7).

**What standard practice requires.** Contact size below the mean free path or inelastic length, or diagnostic evidence in its place (judgement).

**Assessment.** Sound as far as disclosed: the paper states that the regime cannot be estimated and that dips show non-ideality. Gap: the number of contacts made and the rule for showing four are not given.

**Claims affected.** A-04, A-05, C-07.

**What would close it.** A table of all contacts with RN, crystal, TcA, dip position and fitted Δ.

## Topic 2: normalization and fit window

**What the paper does.** Divides by the curve just above TcA; fits |V| ≤ 2 mV, narrowed with temperature to 1–1.5 mV (p.5–6).

**What standard practice requires.** Window dependence shown; rule stated (judgement).

**Assessment.** Sound at 4.37 K (three windows give Δ within 0.02 meV; reproduced by the review). Gap: no rule or test for the temperature-dependent narrowing.

**Claims affected.** C-01, C-02.

**What would close it.** Δ(T) with a fixed window beside the narrowed one.

## Topic 3: dips and series resistance

**What the paper does.** Adds a phenomenological current-dependent resistance to 2D-BTK (Eq. 3, Fig. 6).

**What standard practice requires.** A model for the series term, with its onset and magnitude reported (judgement).

**Assessment.** Sound in comparing the two analyses, which agree on Δ(T). Gap: R_M(V), B and the terms of ref. [21] that were dropped are not reported; the onset is below Δ/e near TcA (C-06).

**Claims affected.** B-03, C-06, A-04.

**What would close it.** Plot R_M(V) per temperature and list B.

## Topic 4: uncertainties

**What the paper does.** Error bars are the spread over 1D/2D BTK and minimization algorithms; the Δ0 uncertainty is a band between two curves (p.7).

**What standard practice requires.** A stated uncertainty with its components (C-UNCERTAINTY).

**Assessment.** Gap: between-contact and between-crystal spread, Γ–Δ–Z correlation, temperature and voltage calibration are not included. Scatter in PC1 near 6 K exceeds some bars.

**Claims affected.** C-04, C-07.

**What would close it.** An error budget and more contacts.

## Topic 5: test of gap symmetry

**What the paper does.** One hand-set or unstated-fit parameter set of the nodal form, two injection directions (Fig. 8).

**What standard practice requires.** Competing models fitted with the same freedom over the allowed orientations (judgement; P-17, P-18).

**Assessment.** Gap, and the one that most affects a headline conclusion. Review calculation: 3D BTK, hemisphere integration (24 and 40 point grids agree to within 0.00004 in rms for x, y and z), thermal smearing at 4.37 K, Dynes Γ, Z_eff = Z/cos(incidence angle), specular reflection with the relative sign of the gaps, same transparency weighting for all directions; data are the PC2 points extracted from the vector paths of Fig. 8; least squares over Ω, Γ, Z with the coefficient 0.45 fixed. Over a grid of 15 normals (θ = 0, 30, 45, 60, 90°; φ = 0, 45, 90°; the θ = 0 entries coincide), the best is θ = 90°, φ = 90° (rms 0.0013 for |V| ≤ 2 mV, 0.0016 for ≤ 2.5 mV). Several normals near y fit nearly as well (0.0017–0.0023 for |V| ≤ 2.5 mV). At the paper’s parameters the code lies about 0.003 above the green and red curves of Fig. 8, a nearly constant offset; refitting with it subtracted gives 0.0052 (x), 0.0015 (y) and 0.0058 (z). A 3D s-wave fit gives 0.0008. The model assumes a spherical Fermi surface and a single direction per contact.

**Claims affected.** D-02, D-03.

**What would close it.** Oriented facets, or the full orientation scan in the paper.

## Topic 6: availability

**What the paper does.** Data within the article or on request; no code.

**What standard practice requires.** Deposited data and code (C-AVAILABILITY).

**Assessment.** Gap. The vector figures allowed this review to recover one spectrum.

**Claims affected.** none.

**What would close it.** Deposit spectra and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topics 2, 3 |
| P-3 | Propagated uncertainties | departs | Topic 4; C-07 |
| P-4 | Calibrations stated | not enough detail to tell | Topic 4 |
| P-5 | Controls shown | departs | Au-tip controls mentioned, not shown |
| P-6 | Alternatives tested | departs | B-03, D-02 |
| P-7 | Contact selection independent | departs | C-02 |
| P-8 | Processing steps described | departs | Topic 2 |
| P-9 | Robust to window, model | complies | C-01, C-06 |
| P-10 | Conclusions match evidence | departs | C-05, D-01 to D-03 |
| P-11 | Same samples and values | departs | A-02; C-04 |
| P-12 | Figures match text | departs | B-05, D-03 |
| P-13 | Numbers recompute | complies | C-04, E-01 |
| P-14 | Independent crystals, contacts | departs | C-07 |
| P-15 | Scatter and error bars | departs | C-05 |
| P-16 | Spectroscopic regime shown | not enough detail to tell | Topic 1 |
| P-17 | Fit uniqueness | departs | Topic 5 |
| P-18 | All orientations tested | departs | Topic 5 |
| P-19 | Dips modelled, window below onset | complies | Topic 3; C-06 (near TcA only partly) |

## Effect on verdicts

No verdict changed.
