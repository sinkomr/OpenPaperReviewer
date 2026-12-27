# Phase 5: Methods

## Topic 1: Image formation and calibration

**What the paper does.** 1D Fourier-optics model with coherence envelopes, defocus calibrated from diffracted microspots, aberration coefficients parameterised, angular spread from a spot width (pp. 12-13, S2-S3).

**What standard practice requires.** An image model with measured optics parameters and stated uncertainties; the model of Schramm et al. [C-003] (not read).

**Assessment.** Sound in structure: the parameters are listed and the 35 pm value reproduces. Gap: no uncertainty on heights; defocus calibration is ±14 %; σα rounded up; the defocus of each movie is not listed, and the simulations use −50 µm.

**Claims affected.** A-05, B-06.

**What would close it.** A defocus column in Suppl. Table 1 and a propagated height uncertainty.

## Topic 2: Excitation and specimen state

**What the paper does.** Pumps at 9.2-16.2 mJ/cm² at 610 kHz; annealed at 450 K; models heating and thermal expansion only (pp. 12-14, S1).

**What standard practice requires.** For a material with laser-driven CDW transitions, the fluence compared with thresholds and the phase under pumping checked [C-001].

**Assessment.** Gap: the paper shows the NC to IC transition at a lower fluence (Ext. Fig. 1f) but does not discuss it for the movies. Base temperature under 610 kHz pumping is not given.

**Claims affected.** B-01, C-05.

**What would close it.** Fluence series with micro-LEED.

## Topic 3: Modelling and parameter adjustment

**What the paper does.** COMSOL plane strain, theoretical stiffness [C-002], absorption depth 50 nm (ellipsometry 23.5 nm), fluence 8.91 and 2.61 mJ/cm², defocus −50 µm (p. S4).

**What standard practice requires.** Inputs fixed independently, or fits declared with sensitivity.

**Assessment.** Sound: the adjustments are disclosed, and frequencies and speeds depend on elasticity and geometry, not on them; my independent mode calculation agrees. Gap: amplitude agreement is not a test; the free-standing case needs a 5.2-fold lower fluence.

**Claims affected.** C-01, D-02, D-04.

**What would close it.** Residuals against alternative depth, thickness and interface stiffness.

## Topic 4: Processing and dispersion analysis

**What the paper does.** Registration, averaging, frame-mean Debye-Waller correction, per-pixel t>0 normalisation, edge-parallel averaging, zero-padded 2D FFT with a Kaiser window (pp. 13-14).

**What standard practice requires.** Steps described and results robust to them.

**Assessment.** Mostly sound and clearly described. Gaps: no ridge fits or errors; "Unless stated otherwise" leaves which maps were frame-mean corrected implicit; per-pixel normalisation removes static and slow components, which bears on low-q weight.

**Claims affected.** B-05, D-01, D-03.

**What would close it.** Fitted ridges with uncertainties and the unnormalised maps.

## Topic 5: Controls, replication and independent checks

**What the paper does.** One flake, one specimen; SEM and AFM afterwards (p. 15).

**What standard practice requires.** For a method demonstration one specimen is acceptable; structural inferences need an independent check.

**Assessment.** Sound for the demonstration. Gap: no fluence series, no unpumped comparison beyond negative delays, no cross-section for buried features, no AFM shown for the second region.

**Claims affected.** D-04, E-03, E-06.

**What would close it.** AFM and cross-sections of the named regions.

## Topic 6: Availability

**What the paper does.** Data on request; no code statement; eight videos supplied.

**What standard practice requires.** A repository for data and code.

**Assessment.** Videos are a real strength: they allowed the velocities to be re-measured here. Gap: no deposited data or code.

**Claims affected.** none.

**What would close it.** Deposit image stacks, analysis code and COMSOL files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties propagated | departs | A-05, B-05; Topic 1 |
| P-3 | Null comparisons | not enough detail to tell | Topic 5 |
| P-4 | Alternatives tested | departs | C-05, D-04, E-03 |
| P-5 | Processing described | complies | Topic 4 |
| P-6 | Evidence matches claim | departs | B-06, A-07 |
| P-7 | Internal consistency | departs | A-04, D-02 |
| P-8 | Number of samples and repeats | complies | p. 15; E-01 |
| P-9 | Image model valid | complies | A-05 |
| P-10 | Resolution in operating mode | departs | A-07 |
| P-11 | CDW thresholds considered | departs | C-05 |
| P-12 | Inputs independent of data | departs | C-01, D-02 |
| P-13 | Constants match phase | not enough detail to tell | ref_43 |
| P-14 | Alternative geometries tested | departs | D-04 |

## Effect on verdicts

No verdict changed.
