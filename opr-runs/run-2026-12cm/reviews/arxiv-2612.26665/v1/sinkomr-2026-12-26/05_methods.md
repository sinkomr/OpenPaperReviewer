# Phase 5: Methods deep-dive

## Topic 1: Samples and their description

**What the paper does.** A 38 nm film on LaAlO3, cut into a vdP sample (RRR 72 after ageing, 98 as grown) and a four-probe piece (RRR 60) (pp. 3, 5, 14). Growth and strain are taken from ref. [23].

**What standard practice requires.** Say which piece and state carries each result, and how many films were measured.

**Assessment.** Sound that captions of Figs. 1–4 give RRR for each data set. Gap: the RRR 60 piece's origin and its mobility are not given; p. 6 refers to the RRR 60 film as "Fig. 2", which shows RRR 72; the abstract's maxima are for RRR 60 without saying so. One film per geometry.

**Claims affected.** C-01, C-12, C-13.

**What would close it.** A sample table with RRR, n, μ and the date of each measurement.

## Topic 2: Magnetotransport measurement and geometry

**What the paper does.** Delta-mode vdP and AC four-probe, ±7 T, 100-point I–V slopes; four-probe data symmetrized by removing the Hall part (p. 14).

**What standard practice requires.** Current, contact geometry, field symmetrization for both set-ups, rotator alignment, repeat rotations.

**Assessment.** Sound: two contact geometries, two films, field rotation in two planes, which separates field–current from field–film angle. Gap: excitation current, contact spacing, alignment and repeatability are not stated, and symmetrization of the vdP data is not stated.

**Claims affected.** C-09, E-06, C-07.

**What would close it.** Up and down rotations overlaid, with a zero-field or non-magnetic reference scan.

## Topic 3: Analysis of the angle dependence

**What the paper does.** Describes symmetry and fine structure by eye and states MR ∝ |cos θ| (pp. 4–6).

**What standard practice requires.** A fit or harmonic decomposition with residuals.

**Assessment.** Gap. The review digitized the 7 T curves from the embedded figure images and fitted cos 2nθ and sin 2nθ, n = 1–6 (digitizing error about 0.3 mΩ or 0.3 % MR). Two-fold amplitudes: 18.6 mΩ (5 K), 11.9 mΩ (55 K), 5.1 % (θ⊥), 14.9 % (θ∥). Four-fold/two-fold at 7 T: 0.12, 0.15, 0.13, 0.06; in θ⊥ at 1, 2, 3 T it is about 1, 4 and 1.2, a plain four-fold term. |cos θ| itself would give 0.2 and zero MR at 90°.

**Claims affected.** C-04, C-09, E-03, E-06.

**What would close it.** The same decomposition from the raw data, at every field and temperature.

## Topic 4: Two-band analysis and its consequences

**What the paper does.** Fits the Hall resistance with two carriers (S3, not supplied) and uses n and μ to assign the MR (pp. 4, 8–9).

**What standard practice requires.** Fit Hall and longitudinal resistance together, or at least check that the parameters reproduce ρxx(B) [C-003]; give uncertainties.

**Assessment.** Sound: the values reproduce Rs(0) (0.172 against 0.166 Ω at 5 K; 0.377 against 0.379 Ω at 55 K) and the Hall resistance at 7 T. Gap: with the same values the two-band MR is 6 % at 5 K and 0.5 % at 55 K against 65 % and 15 % measured. The fit therefore does not describe the longitudinal channel, and channel 2 holds 9.8 % of the conductance. No uncertainties.

**Claims affected.** B-04, B-05, D-06, D-09.

**What would close it.** A joint fit or a Fermi-surface Boltzmann calculation of ρxx and ρxy.

## Topic 5: Length scales and derived numbers

**What the paper does.** kF, lf, rc, λF, B* and l_eff from a spherical-pocket formula (pp. 8–11).

**What standard practice requires.** State the assumption and recompute consistently.

**Assessment.** kF, lf, rc, λF, μB, B* recompute. l_eff does not. The spherical pocket assumed for carrier 2 (kF = 1.7 nm^-1) does not correspond to a reported CaVO3 sheet [C-002]. Two statements about 55 K (densities, low-field limit) contradict the paper's numbers.

**Claims affected.** B-06, D-08, E-04, E-09, E-10.

**What would close it.** Corrected numbers with the assumption stated.

## Topic 6: Surface-scattering model

**What the paper does.** Plots Soffer's specularity against the magnetic-field angle (Fig. 5) and argues from it (pp. 10–11).

**What standard practice requires.** p evaluated at each electron's incidence angle and inserted in a transport calculation [C-005].

**Assessment.** Gap: the angle is the wrong variable and no resistance is computed.

**Claims affected.** E-07, E-08.

**What would close it.** A size-effect MR calculation over the Fermi surface.

## Topic 7: Controls for mechanism

**What the paper does.** Compares two films of RRR 72 and 60 in two geometries.

**What standard practice requires.** Variation of the claimed cause: thickness, disorder, strain; a bulk crystal in the same geometry.

**Assessment.** Gap: no such control. The comparison is a useful reproducibility check of the averaged MR.

**Claims affected.** D-01, E-01, E-02, F-01, F-02.

**What would close it.** A thickness series at fixed RRR, and a disordered film measured in the same angle geometry.

## Topic 8: Availability

**What the paper does.** No data or code statement; the supplementary material is not posted.

**Assessment.** Gap.

**Claims affected.** E-07 (S6), B-01 (S2), B-04 (S3).

**What would close it.** Post S1–S6 and the raw ρ(θ, B) data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis steps repeatable | departs | Topic 2 |
| P-3 | Uncertainties on derived values | departs | Topic 4; C-13 |
| P-4 | Field and rotator calibration | not enough detail to tell | Topic 2 |
| P-5 | Control without the cause | departs | Topic 7 |
| P-6 | Alternatives tested | departs | D-01, D-09 |
| P-7 | Fine structure reproducible | not enough detail to tell | C-09 |
| P-8 | Conclusions match results | departs | D-09, F-02 |
| P-9 | Independent lines of evidence | departs | D-06, E-07 |
| P-10 | Consistency across sections | departs | Topic 1; E-03 |
| P-11 | Numbers recompute | departs | Topic 5 |
| P-12 | Figures show what text says | departs | A-03, C-05 |
| P-13 | Number of films | complies | Topic 1 |
| P-14 | MR size vs multi-band values | departs | Topic 4 |
| P-15 | Harmonic decomposition | departs | Topic 3 |
| P-16 | Specularity angle | departs | Topic 6 |
| P-17 | Bulk anisotropy separated | departs | E-01 |
| P-18 | Disorder MR discriminated | departs | D-01 |

## Effect on verdicts

No verdict changed.
