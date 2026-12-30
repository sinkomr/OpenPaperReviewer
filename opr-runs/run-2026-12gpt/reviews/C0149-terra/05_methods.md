# Methods deep-dive

## Topic 1: Growth and replication

**What the paper does.** Molecular beam epitaxy and annealing of FeSe/Nb-doped STO are described (p. 15); a NbSe2 reference is measured. Fig. 2 shows registered topography and conductance.

**What standard practice requires.** Disclose independent specimens, tips, fields and selection, with growth and characterization detail (P-1, P-20, P-22); the FeSe overview [C-004] documents interface variability.

**Assessment.** Gap: independent film and tip counts are not given. Repeated pixels or spectra do not establish independent replication. Supplementary Fig. 4 is said to show variation between measurements but was not provided.

**Claims affected.** A-02, B-01, D-04.

**What would close it.** Supply specimen/tip inventory and all independent registered maps.

## Topic 2: Junction and spectral assignment

**What the paper does.** Nb conditioning, lock-in 973 Hz, setpoints and spectra are given (pp. 3–4, 15). Zero-bias and finite-bias peaks both approximately scale with inverse resistance squared (Fig. 1d).

**What standard practice requires.** Characterize the superconducting electrodes and distinguish phase-diffusive current from other channels; [C-001] fits the junction environment and uses microwave response.

**Assessment.** Sound qualitative consistency; gap in discrimination and calibration access. No lock-in amplitude, local environment fit or independent normal-state control appears in the available main text; Nb and normal-tip checks are referred to absent Figs. S1–S2. Temperature, field, or RF tests could discriminate the process, although any one specific control is not mandatory.

**Claims affected.** A-02–A-05, B-01, D-02.

**What would close it.** Provide calibration spectra and an electrode-normal comparison or junction-environment analysis.

## Topic 3: Scale and units

**What the paper does.** Fig. 2 caption reports −30 mV/80 nA = 375 kΩ = 2.67 μS; NbSe2 uses −5 mV/10 nA = 500 kΩ = 2 μS. These are consistent with their reported settings, but are not identical junction conditions.

**What standard practice requires.** Verify scales and phase-diffusion regime [C-001].

**Assessment.** Sound arithmetic; uncertainty in physical regime. As a rough equal-gap tunnel-junction scale using Δtip=1.4 meV and RN=375 kΩ, Ic≈πΔ/(2eRN)≈5.9 nA and EJ/kB=ℏIc/(2ekB)≈0.14 K. At the quoted bath 0.03 K this scale is not automatically small, though the asymmetric FeSe gap, actual coupling and effective noise temperature can change it substantially. This is not an estimate of the measured Ic or proof that phase diffusion fails. A junction-environment fit is needed to test the proportionality locally.

**Claims affected.** A-04, C-03, D-02.

**What would close it.** Measure or fit effective noise temperature, impedance and position dependence; report Ic or an experimentally constrained bound.

## Topic 4: Registry, noise and processing

**What the paper does.** Simultaneous topography and conductance, a common atomic overlay, site spectra and line profiles are displayed in Fig. 2. Fig. 3a appears to be a crop of the experimental map, and is described as an experimental map, not an independent replicate. The FeSe and NbSe2 images have different structural textures.

**What standard practice requires.** Report lattice registration, drift, processing, uncertainty and zero threshold (P-3, P-9–11, P-18–19).

**Assessment.** The site spectra provide supporting information for the map. No quantified registry, noise floor, zero confidence bound or processing pipeline is supplied in the main PDF; exact zero and robustness cannot be assessed from colours alone.

**Claims affected.** B-01–B-04, D-02.

**What would close it.** Release raw co-registered maps, registration procedure, error maps and independent repeat scans.

## Topic 5: Theory and alternatives

**What the paper does.** One-orbital no-SOC d-wave model, Wannier projection, BCS tip and a separate NbSe2 model (pp. 16–17); compares measured g0 and calculated |IJ| visually. A mirror exchanges opposite-sign bonds in the idealized junction. Supplementary Fig. 5 and Tables 1–2 are said to contain alternative-state maps and parameters.

**What standard practice requires.** Compare the observable in the same scale, specify Wannier and tip weights, test symmetry and relevant realistic effects; [C-002] treats the signed and absolute current separately and [C-003] treats SOC explicitly.

**Assessment.** The symmetry construction is internally plausible and the qualitative map resemblance is visible. The measured quantity is g0∝|IJ|², not |IJ|; no quantitative residuals or model robustness study is visible. The mere lack of symmetry-protected nodes in an s state does not mathematically exclude accidental near-zero lines in a particular tunnel matrix element. Absence of the supplementary information prevents evaluating the stated comparison.

**Claims affected.** C-03–C-05, D-02–D-05.

**What would close it.** Supply model inputs, signed and squared-current maps, alternative-state calculations, and robustness to junction symmetry and SOC.

## Topic 6: Data and code

**What the paper does.** Data are said to be in the paper and Supplementary Information or available from corresponding authors on reasonable request (p. 17).

**What standard practice requires.** Accessible raw data and enough code and parameters to reproduce the analysis (P-1–2).

**Assessment.** Gap: the supplied PDF has no supplement, raw data repository or code statement. This limits independent assessment rather than disproving the results.

**Claims affected.** A-02–A-03, B-01, C-05, D-04.

**What would close it.** Deposit the supplementary material, raw maps, code, metadata and model parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Source data availability | departs | Topic 6 |
| P-2 | Analysis reproducibility | departs | Topics 5–6 |
| P-3 | Reported uncertainty | departs | Topic 4 |
| P-4 | Uncertainty propagation | not enough detail to tell | Topics 3–5 |
| P-5 | Instrument calibration | not enough detail to tell | Topic 2 |
| P-6 | Negative control | complies | Topic 2, B-05 |
| P-7 | Expectation protections | not enough detail to tell | Topic 1 |
| P-8 | Alternatives tested | departs | Topics 2, 5 |
| P-9 | Processing steps | not enough detail to tell | Topic 4 |
| P-10 | Unprocessed measurements | not enough detail to tell | Topic 6 |
| P-11 | Processing robustness | not enough detail to tell | Topic 4 |
| P-12 | Exceptional evidence | not applicable | no tier-3 claim registered |
| P-13 | Independent evidence | departs | Topics 2, 5 |
| P-14 | Conclusion scope | departs | Topic 5 |
| P-15 | Physical scales | not enough detail to tell | Topic 3 |
| P-16 | Values and sample consistency | not enough detail to tell | Topics 1, 3 |
| P-17 | Arithmetic reproduction | complies | Topic 3 |
| P-18 | Figures match wording | not enough detail to tell | Topics 4–5 |
| P-19 | Independent image detail | complies | Topic 4; FeSe and NbSe2 differ, Fig. 3a is a repeat/crop |
| P-20 | Independent sample counts | departs | Topic 1 |
| P-21 | Effect sizes and uncertainty | departs | Topic 4 |
| P-22 | Selection rules | not enough detail to tell | Topic 1 |
| P-23 | Scatter and noise | not enough detail to tell | Fig. 1d; no noise bars |
| P-24 | Phase diffusion identification | not enough detail to tell | Topics 2–3 |
| P-25 | Continuum and observables | not enough detail to tell | Topic 5 |
| P-26 | Spin–orbit and pockets | not enough detail to tell | Topic 5 |
| P-27 | Gap calibration | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
