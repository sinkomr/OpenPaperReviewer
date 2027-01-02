# Phase 5: Methods

The reviewer wrote an independent NumPy version of the stated model (Vogl sp3s* parameters, hydrogenic transforms with Z = 4.90, 4.29, 8.7, plane-wave final state, no spin-orbit, envelope taken at its peak). The parameters were taken from the paper and its archived code [C-019]; the authors' code was read and not run. Numbers below are calculation, not measurement.

## Topic 1: SX-ARPES across photon energies, normalization

**What the paper does.** hν 350-1500 eV; "background subtracted, without further normalization" (p. 3); Fig. 2a compares peak heights across hν.

**What standard practice requires.** Intensities at different hν are compared after dividing by the photon flux; the beamline's flux at fixed resolving power depends on energy [C-012].

**Assessment.** Gap. Flux, analyzer transmission and footprint are not corrected or bounded. The inner potential and the k⊥ conversion are not given.

**Claims affected.** D-02, D-05, D-06.

**What would close it.** Flux-normalized data, or a ratio to a reference signal recorded in the same scan.

## Topic 2: Matrix-element model

**What the paper does.** Eqs. (3)-(5), tight binding plus finite-well envelope.

**What standard practice requires.** A statement of selection rules from the space group, and tests of which terms produce which feature.

**Assessment.** The formula is sound and reproducible: the reimplementation gives relative peaks (zone 8 +k0 = 1) of 0.47 and 0.12 (zone 12), 0.16 and 0.11 (zone 16), against 0.45, 0.12, 0.14, 0.09 read from Fig. 2a. Zones 10 and 14 come out zero. Two explanations in the text do not follow from it (below).

**Intra-zone asymmetry.** At k = (0,0,±0.74) the coefficients of s, pz and s* on atom B equal those on atom A. With one orbital type M(±k0) ∝ φ(q) Σ_α c_α(±k0) e^{-iG·τα}; time reversal gives c(−k0) = c*(k0), and e^{-iG·τ} is ±1 for G = (0,0,even), so |M| is the same. Numerically, at equal |q|:

| Orbitals kept | −k0/+k0, l = 12 | l = 16 |
|---|---|---|
| all | 0.25 | 0.50 |
| s only | 1.00 | 1.00 |
| pz only | 1.00 | 1.00 |
| s* only | 1.00 | 1.00 |
| s + s* | 1.00 | 1.00 |

So the asymmetry is s-p interference. The B/A ratio of 1 is in the convention of Eq. (3), where the position phase sits outside the coefficients; counting k·τ in the atomic amplitudes gives ±67°, which the final-state phase cancels to −G·τ for both valleys.

**Where the extinction is exact.** For the lowest conduction state the intensity at l = 10 and 14 is zero to machine precision for k∥ = 0 to 0.2·2π/a at kz = 0.74. For heavy and light holes the sublattice factor in l = 12 (maximum 2) is 0, 0.33, 0.65, 0.84, 1.0 at kz = 0, 0.25, 0.5, 0.74, 1.0 (units 2π/a).

**Claims affected.** A-02, D-07, D-08, D-09, E-02, E-03.

**What would close it.** Print coefficients and switch orbital channels on and off.

## Topic 3: Comparison of model and data

**What the paper does.** Side-by-side images; Fig. 2 simulation rescaled along k⊥.

**What standard practice requires.** At least zone-integrated ratios with uncertainties.

**Assessment.** Gap. Which zones are bright agrees; no number is given. Envelope depth V0, width L and all broadenings are not stated, so the simulation cannot be repeated from the text alone.

**Claims affected.** C-03, C-05, C-07, F-10.

**What would close it.** A table of measured and simulated zone ratios and the parameter values.

## Topic 4: Samples, controls and replication

**What the paper does.** A bulk reference and an As δ-layer (Fig. 1); polarization series (Fig. S2).

**What standard practice requires.** Named samples per figure and the number of samples or repeats.

**Assessment.** The bulk control for the 2DEG assignment is sound, and the nulls in zones 10 and 14 between strong peaks are a good internal control. Figs. 3 and 4 do not name their sample; numbers of samples and repeats are not given.

**Claims affected.** B-01, B-02, C-01.

**What would close it.** Sample identification per figure.

## Topic 5: Availability

**What the paper does.** Data DOI [38], code DOI [39].

**What standard practice requires.** Resolving identifiers.

**Assessment.** Code: sound. Data: the DOI is not registered [C-018].

**Claims affected.** A-04, A-05.

**What would close it.** Publish the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code reachable | departs | A-04, A-05; Topic 5 |
| P-2 | defined uncertainties | departs | D-01 |
| P-3 | hν and k⊥ calibration | not enough detail to tell | Topic 1 |
| P-4 | controls | complies | B-02, C-01; Topic 4 |
| P-5 | ordinary alternatives tested | departs | D-02, D-05, D-10 |
| P-6 | processing and raw data | departs | A-04; Topic 1 |
| P-7 | conclusions match results | departs | C-04, C-05, F-09 |
| P-8 | novelty against known results | not enough detail to tell | F-01 |
| P-9 | internal consistency | departs | C-03, F-04, F-08 |
| P-10 | number of samples | departs | Topic 4 |
| P-11 | flux normalization | departs | D-02; Topic 1 |
| P-12 | k⊥ resolution | complies | A-01 |
| P-13 | space-group selection rules | departs | D-09, F-01 |
| P-14 | numerical model-data agreement | departs | C-07; Topic 3 |
| P-15 | mechanism separated term by term | departs | D-08, E-02; Topic 2 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in 07_verification.md.
