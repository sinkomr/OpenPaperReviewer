# Phase 5: Methods deep-dive

## Topic 1: TrARPES measurement and its controls

**What the paper does.** Circular, opposite-circular and linear mid-infrared pumping of exfoliated monolayer graphene, with delays on and off overlap (Figs. 2-4).

**What standard practice requires.** A condition in which the effect should be absent; separation of initial-state changes from photon-dressed final states [C-003]; stated resolution [C-001].

**Assessment.** Sound on controls: the polarization and delay contrasts are the strongest evidence in the paper. Gap: energy and momentum resolution, temperature, substrate and the number of flakes or repeated datasets are not stated.

**Claims affected.** B-01, C-01, D-01.

**What would close it.** State resolutions and substrate; show a repeat on a second flake.

## Topic 2: Pump fluence and field at the sample

**What the paper does.** Quotes 9.0 mJ/cm2 and 1.0 +/- 0.2e8 V/m "following the calculations in previous work29" (p. 16).

**What standard practice requires.** Fluence measurement, spot size, substrate optical constants and Fresnel factor, as the preprint of ref. 29 gives for its own sample [C-001].

**Assessment.** Gap. E = sqrt(2F/tau x sqrt(mu0/eps0)) = sqrt(2 x 90 J/m2 / 121e-15 s x 376.7 ohm) = 7.5e8 V/m (linear-equivalent vacuum amplitude); 5.3e8 V/m as a circular amplitude. The stated 1.0e8 V/m implies a transmission of 0.13-0.19; ref. 29's 0.38 would give 2.0-2.8e8 V/m. Without the substrate this cannot be resolved. Figure 4 uses 10 mJ/cm2 (field scaling 1.054).

**Severity.** Minor (set in Phase 7): the existence, polarization and timing results do not use the field value, and the simulation at the stated field reproduces the measured gap (Fig. 3b,d; p. 9).

**Claims affected.** B-03; the quantitative side of C-09 and E-03.

**What would close it.** Substrate, index, spot size and factor, or an in-situ field calibration.

## Topic 3: Peak fitting and the gap value

**What the paper does.** Six Lorentzians per EDC, window 0.014 1/A, uncertainty from fit statistics and window choice (p. 16). No constraints or background are stated.

**What standard practice requires.** Stated model and constraints, and a check that the value survives reasonable changes (P-7).

**Assessment.** Gap. Refit, redone in Phase 7, of the data points of the K EDC in Fig. 3h (embedded page-10 image; 470.8 pixels per eV; 77 points located by disk matching; unweighted least squares; free constant offset; 300 random starts; full widths bounded 0.05-0.5 eV):

| Model | RMS residual (peak 202) | AICc | Inner splitting (eV), best (within 10% of best residual) |
|---|---|---|---|
| 4 Lorentzians | 3.85 | 242 | 0.375 (0.29-0.375) |
| 4 Gaussians | 3.71 | 237 | 0.37 (0.30-0.37) |
| 5 Lorentzians | 3.48 | 237 | 0.28 (0.28-0.37) |
| 6 Lorentzians | 3.32 | 240 | 0.27 (0.20-0.32) |
| 6 Gaussians | 3.37 | 242 | 0.33 (0.21-0.33) |

A second trace, of the plotted line in Fig. 3f (72 resampled points), gives 0.37, 0.375, 0.28, 0.21 (0.21-0.31) and 0.32 eV in the same order; on it the six-peak fits are preferred over the four-peak ones more clearly. With six Lorentzians, fixing the splitting at 0.20, 0.25, 0.30 and 0.35 eV gives residuals of 3.33, 3.37, 3.40 and 3.48. A trace of the fit curve drawn in Fig. 3h returns the paper's splitting (0.206 eV), which checks the digitization. The points are read from a plot without error bars, so the model comparison is approximate.

**Claims affected.** C-07, C-08.

**What would close it.** Fits to the raw counts with stated constraints, and the spread across models.

## Topic 4: Floquet calculations and topology

**What the paper does.** Tight-binding Floquet bands and TrARPES simulation at 1.0e8 V/m (Figs. 2-4); high-frequency Eq. (2); Berry curvature and partial Chern number (Fig. 5b, Extended Data Fig. 1).

**What standard practice requires.** Perturbative formulae used within range, and derived quantities computed at the experimental parameters [C-002].

**Assessment.** The spectral simulations agree with an independent K-point calculation (0.216 eV). Gap: Eq. (2) gives 0.291 eV at beta = 0.685; Fig. 5b marks about 0.09 eV (about 0.6e8 V/m); Extended Data Fig. 1 is for a weak field.

Recomputation: H(t) = hbar v_F (k . sigma) + g (sigma_x cos wt + sigma_y sin wt), g = v_F e E0/w, hbar w = 0.31 eV, v_F = 1e6 m/s, Floquet harmonics -12..12, lower band of the zone (-hbar w/2, hbar w/2) followed from k = 0. The rotational symmetry gives C_Lambda from <sigma_z/2 + m> at radius Lambda minus its value at k = 0, times two valleys.

| Lambda (1/A) | 0.005 | 0.01 | 0.015 | 0.02 | 0.0235 | 0.028 | 0.035 | 0.045 |
|---|---|---|---|---|---|---|---|---|
| \|C_Lambda\|, E0 = 1e7 V/m | 0.96 | 0.98 | 0.99 | 1.05 | 1.92 | 2.92 | 2.99 | 2.99 |
| \|C_Lambda\|, E0 = 5.9e7 V/m | 0.17 | 0.41 | 0.65 | 1.12 | 1.67 | 2.27 | 2.61 | 0.96 |
| \|C_Lambda\|, E0 = 1.0e8 V/m | 0.03 | 0.17 | 0.68 | 1.66 | 2.15 | 2.44 | 2.34 | 0.67 |

A Wilson loop on circles of radius Lambda, which does not use the symmetry, gives the same values modulo 2. In Phase 7 a tight-binding implementation of Eq. (1) (t0 = 3.09 eV, harmonics -8..8, plaquette sum of the curvature over discs around K and K') gave the same values to within 0.01.

**Claims affected.** E-01, E-03, E-05, E-06, F-01, F-02, F-03.

**What would close it.** The same figures at the experimental field.

## Topic 5: Availability

**What the paper does.** Data in the article, more on request; no code statement.

**What standard practice requires.** Deposited spectra and fit or simulation code.

**Assessment.** Gap for reanalysis: this review had to digitize plots.

**Claims affected.** C-08, E-03.

**What would close it.** Deposit EDCs, fit scripts and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Quantities consistent and reproducible | departs | B-03, E-03, Topics 2, 4 |
| P-3 | Effect absent in control | complies | D-01; R3 under linear pump missing, C-04 |
| P-4 | Alternatives tested by measurement | complies | C-01, D-02 |
| P-5 | Tier-3 evidence and independent probes | departs | A-04, E-05 (one technique; no topological observable) |
| P-6 | Conclusions within results | departs | E-06, F-01, F-02 |
| P-7 | Processing and fit repeatable | departs | Topic 3 |
| P-8 | Samples and repeats stated | departs | Topic 1 |
| P-9 | Uncertainties with origin | departs | C-08, D-04, B-03 |
| P-10 | Resolution stated and adequate | not enough detail to tell | Topic 1 |
| P-11 | Field derivation reproducible | departs | Topic 2 |
| P-12 | Volkov and matrix-element effects | complies | C-01; simulation includes Volkov with a phenomenological alpha_V = 0.7 |
| P-13 | Perturbative formula within range | departs | E-01 |
| P-14 | Topology at experimental drive | departs | E-03, E-05 |

## Effect on verdicts

No verdict changed.
