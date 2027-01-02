# Phase 5: Methods deep-dive

## Topic 1: Second-harmonic Hall torque extraction

**What the paper does.** Names the technique and Eq. (2); shows R2ω(Hx) (Figs. 1d, 4) and angles (Fig. 5d). No fit function, fit range, term list or HDL-J plot.

**What standard practice requires.** For in-plane films with H along the current, separate the damping-like term (∝ 1/(H+Hk)) from field-like plus Oersted (planar Hall, ∝ 1/H) and from thermoelectric terms [C-011], [C-007]; ordinary Nernst matters in Bi-based films [C-012].

**Assessment.** Gap, the largest in the paper. Linearity in current is not shown, the Fig. 1d and Fig. 4 units disagree, and the size estimate in B-02 does not match the traces.

**Claims affected.** B-02, B-03, B-04, B-05, D-03, D-05, E-06.

**What would close it.** Angle scans at several currents, fit curves, HDL against J per sample, sign and magnitude reference stacks.

## Topic 2: AHE, Hk and Ms

**What the paper does.** Hz loops (Fig. 4); Ms, Hk, RH against temperature (Fig. 5).

**What standard practice requires.** Hk and RAHE from loops reaching saturation [C-007]; a stated magnetometry method.

**Assessment.** Cold-cap loops saturate: sound. Hot-cap loops do not; Ms method is not given.

**Claims affected.** B-07, B-02.

**What would close it.** Higher-field loops; magnetometry with dead-layer-aware volume.

## Topic 3: Structural characterisation (XRD, TEM)

**What the paper does.** Out-of-plane and in-plane XRD; TEM with FFT.

**What standard practice requires.** Consistent labelling of cap family and temperature (P-6).

**Assessment.** Sound for the broad disorder result, with two independent probes. The 400 °C (220) peak contradicts one sentence; Fig. 2c and Fig. 3 do not state the cap family.

**Claims affected.** A-02, A-03.

**What would close it.** Labels, and a crystalline fraction or grain size.

## Topic 4: XRR and EELS

**What the paper does.** Per-layer density and roughness (Fig. 7), element profiles (Fig. 8), derived Pt fraction and W integral (Figs. 9, 10).

**What standard practice requires.** Fit curves and parameter uncertainties; composition uncertainty and separation of roughness from diffusion. Unverified reviewer judgement (P-12, P-13).

**Assessment.** Gap. EELS across seven samples is a good data set. Densities up to 19.3 g/cc are high against a rough estimate from the EELS composition, and have no uncertainties; integration limits are not given.

**Claims affected.** C-01, C-03, C-05, D-03.

**What would close it.** XRR curves, fit model, a covariance or ensemble of fits, EELS error analysis.

## Topic 5: Sample traceability, statistics and data selection

**What the paper does.** Shows one or two torque points per condition (Fig. 5d); uses other SHA values in Figs. 6-10.

**What standard practice requires.** A sample list, replicate counts, uncertainties and stated exclusions (P-2, P-7).

**Assessment.** Gap. The Figs. 6-10 samples cannot be matched to Fig. 5; one Fig. 8 sample is missing from Fig. 10.

**Claims affected.** C-03, D-03, D-05, B-05.

**What would close it.** One table of all samples with every measured quantity.

## Topic 6: Availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited data and analysis (core card C-AVAILABILITY).

**Assessment.** Gap; with no fit described, the angles cannot be recomputed.

**Claims affected.** B-02, D-03.

**What would close it.** Raw harmonic sweeps and fit scripts in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 5 |
| P-3 | Reference stacks and nulls | departs | B-03, D-05 |
| P-4 | Processing described | departs | Topics 1, 4 |
| P-5 | Evidence proportional to claims | departs | B-02, D-05 |
| P-6 | Internal consistency | departs | A-02, B-02, D-03 |
| P-7 | Sample numbers, exclusions | departs | Topic 5 |
| P-8 | Torque term separation | departs | Topic 1 |
| P-9 | Thermoelectric separation | departs | Topic 1 |
| P-10 | Linearity in current | not enough detail to tell | B-02 |
| P-11 | Saturated Hk and RAHE | departs (hot-cap); complies (cold-cap) | B-07 |
| P-12 | XRR fit quality | not enough detail to tell | C-03 |
| P-13 | Roughness against diffusion | departs | C-05 |

## Effect on verdicts

No verdict changed.
