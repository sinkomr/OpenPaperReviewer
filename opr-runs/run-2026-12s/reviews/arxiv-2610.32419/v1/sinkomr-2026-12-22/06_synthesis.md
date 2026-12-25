# Review of "Electron Wavefronts Capture Nanoscale Movies of Hypersound at Surfaces"

| | |
|---|---|
| Paper | arXiv:2610.32419v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a pulsed low-energy electron microscope and films laser-launched surface waves on an exfoliated 1T-TaS2 flake, using defocus contrast. The imaging itself stands: the movies show waves leaving the flake edge, and the slow-wave speed reproduces from the supplied video. The quantitative and structural claims go further than the evidence. No amplitude of a moving wave is measured, and the paper's own simulation implies features of about 100-300 pm. The resolution quoted was measured with a continuous beam. The pumping is above fluences at which this material changes charge-density-wave (CDW) phase, which the model omits. The inference of a detached region rests on a simulation that has the opposite sign to the data for the first 60 ps. None of this removes the central demonstration.

**In plain language.** The authors made a very fast electron microscope that can film tiny ripples running across a crystal surface. The films do show the ripples. How small a ripple it can see, what exactly launches them, and what hidden flaws they reveal are less firmly shown than the paper says.

## 2. What the paper establishes

- Full-field imaging of laser-launched surface waves with reflected electrons (A-01, F-02), with fronts of two different speeds (B-02) near the quoted values (B-04).
- The height-to-phase relation (A-03) and a static ripple of a few tens of pm; the quoted 35 pm reproduces from the stated optics model (A-05), with a rough uncertainty of 25-40 pm (review estimate).
- For the supported region, a heating-plus-elasticity model reproduces speeds, frequencies and the early waveform (C-02, C-03, C-04). An independent mode calculation made for this review, with the paper's constants, gives the 18 GHz mode and the substrate-induced dispersion. The constants match their source.
- The round-trip arithmetic for a 60 ps delay (E-02), the thickness resonance of the modelled plate (D-05), and a confined oscillation near 20 GHz in a continuous, slightly depressed stripe (E-04, E-05).
- Processing steps, optics parameters and material constants are listed, adjustments to model inputs are disclosed, and eight videos are supplied.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Sensitivity and resolution are stated beyond what was measured (B-06, A-07)

The abstract says "picometre-amplitude acoustic waves". No moving wave has a measured height, and no noise floor is given. The paper's Fig. 4c (displacements ×100) shows features of roughly 100-300 pm (read by eye, about ±50 %). A separate estimate from the paper's parameters gives a static expansion of about 260-430 pm (free to laterally held film). The only measured value in pm is the static 35 pm ripple. The "nanometre spatial" resolution comes from a continuous-wave dark-field image of Si (12.4 nm, Ext. Fig. 1c,e), not from pulsed defocused imaging. What stands is imaging of sub-nanometre waves with features of order 100 nm on picosecond-pulse settings. A height amplitude per mode, a noise-equivalent height and a resolution measurement in movie mode would settle it.

#### I-2: The excitation is in the CDW transition range and only thermal expansion is modelled (C-05)

Imaging used 9.2-16.2 mJ/cm² incident. The paper itself shows the NC to incommensurate (IC) transition at 8.82 mJ/cm² (Ext. Fig. 1f). Laulhé et al. report a threshold of 2.8 mJ/cm² absorbed at 240 K with a different pump wavelength [C-001]; here about 7-12 mJ/cm² is absorbed. With the simulation's inputs, the surface temperature rise is about 640 K (review estimate, latent heat ignored; 50 nm absorption depth). A shorter depth raises it; latent heat lowers it. Strain from a CDW change would travel at the same elastic speeds, so waveform agreement cannot tell the sources apart, and amplitudes were fitted. The waves are laser-launched and elastic; "thermoelastic" as the whole cause is not shown. This would be refuted or confirmed by amplitude and onset against fluence across the threshold, with micro-LEED.

#### I-3: The detached-region inference is weakly tested (D-02, D-04)

In Ext. Fig. 2b (right) the data sit near −5 % from 0 to 60 ps while the free-plate simulation sits near +6 %; after about 400 ps they again differ in sign. Agreement is fair from about 80 to 250 ps. The simulated fluence is 5.2 times below the measured one, attributed to likely misalignment. Methods say the thickness was independently measured (p. 14), but no measurement of this region is shown, and no bonded or other-thickness model of this region is compared. A review calculation shows free and bonded plates are distinguishable in principle (phase speed 1.1 against 1.5-1.7 km/s at 5.7 µm⁻¹), so better data could decide. Today the region is consistent with reduced contact, not shown to be detached.

#### I-4: Buried defects are inferred, not observed (E-03)

The delayed V-shaped wave and a cavity simulation make subsurface scattering of the thickness pulse a natural reading. No defect is seen by another method, and the delay places the scatterer only at the bottom interface, where a defect and a plain change in bonding would look alike. A cross-section of one emission site would settle it.

## 4. Minor and cosmetic points

- A-02: sub-ps electron response was measured in diffraction with 0.25 ps laser pulses; the movies used 5-6.4 ps.
- A-04 (cosmetic): Eq. (1) drops the constant, the factor 2 and the sign that Suppl. Eq. (4) has.
- A-06: "strong phase contrast down to wavelengths of few nanometres" is not true of this instrument's transfer function (Fig. 2d).
- B-01: the intensity dip is assigned to Debye-Waller alone; a CDW change is not excluded.
- B-03: wavefronts "below" 100 nm are not clearly demonstrated.
- B-05: 1.4 against 1.2 km/s without uncertainties does not support "strongly dispersive".
- C-01: relative amplitudes were matched by choosing a 50 nm absorption depth (ellipsometry 23.5 nm).
- D-01: "without dispersion" cannot be resolved at this noise level (review slant-stack: 1.0-1.7 km/s).
- D-03: A0 is compatible, but measured and simulated weight peak at different q.
- E-01: one example is shown for "frequently".
- E-06: the lifting exfoliation step is neither modelled nor observed.
- F-01: the roadmap passage cited for the open challenge was not reached.
- F-03: depth ranging is illustrated, not validated.

## 6. References

[43] supports the stiffness values exactly; it is a zero-temperature calculation for the undistorted 1T phase [C-002]. [34] and [10] could not be read [C-003, C-004]. [30], [31], [37], [38] and [46], mentioned in passing, were checked as records only [C-005 to C-009]. Laulhé et al., not cited by the paper, bears on the excitation [C-001].

## 7. Methods

The image model is complete enough to reproduce the static height, but heights carry no uncertainty and the defocus of each movie is not listed. Processing is clearly described; dispersion maps lack ridge fits and errors. One flake is adequate for demonstrating a method, less so for structural diagnoses. Data are on request and no code is offered.

## 8. What would settle the open questions

1. Amplitude in pm per mode and a noise-equivalent height; resolution in movie mode (I-1).
2. Fluence series through the CDW threshold with micro-LEED (I-2).
3. AFM thickness of the second region and residuals for bonded, partly bonded and free models (I-3).
4. Cross-section of one delayed-emission site and of the 20 GHz stripe (I-4, E-06).
5. Fitted dispersion ridges with errors; deposited image stacks and code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: full-field ULEEM imaging of hypersound | established |
| A-07: nanometre and picosecond resolution in this imaging | established in part |
| B-06: picometre-amplitude waves | established in part |
| C-05: thermoelastic generation | established in part |
| D-02: close agreement with a free 90 nm plate | established in part |
| D-04: dispersion distinguishes detached regions | established in part |
| E-03: delayed emission reveals buried defects | established in part |
| F-02: technique established | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | full-field ULEEM imaging | 2 | Supported | none | High |
| A-02 | femtosecond coherent pulses | 2 | Partially Supported | Minor | Medium |
| A-03 | height-to-phase relation | 1 | Supported | none | High |
| A-04 | TIE image relation | 1 | Partially Supported | Cosmetic | High |
| A-05 | 35 pm static ripple | 2 | Supported | none | Medium |
| A-06 | contrast down to few nm | 2 | Partially Supported | Minor | Medium |
| A-07 | spatial and temporal resolution in use | 2 | Partially Supported | Major | Medium |
| B-01 | Debye-Waller dip | 2 | Partially Supported | Minor | Medium |
| B-02 | edge-launched fronts | 2 | Supported | none | High |
| B-03 | wavelengths of 100 nm and below | 2 | Partially Supported | Minor | Medium |
| B-04 | fast and slow modes | 2 | Supported | none | Medium |
| B-05 | slow mode strongly dispersive | 2 | Partially Supported | Minor | Medium |
| B-06 | picometre-amplitude waves | 3 | Partially Supported | Major | Medium |
| C-01 | model reproduces supported region | 2 | Partially Supported | Minor | High |
| C-02 | mode symmetry in simulation | 1 | Supported | none | Medium |
| C-03 | S-like and A-like assignment | 2 | Supported | none | Medium |
| C-04 | dispersion from substrate contact | 2 | Supported | none | High |
| C-05 | thermoelastic generation | 2 | Partially Supported | Major | Medium |
| D-01 | different response at second edge | 2 | Partially Supported | Minor | Medium |
| D-02 | close agreement with free plate | 2 | Partially Supported | Major | High |
| D-03 | A0 identification | 2 | Partially Supported | Minor | Medium |
| D-04 | detachment revealed by dispersion | 2 | Partially Supported | Major | Medium |
| D-05 | 13 GHz breathing modes | 2 | Supported | none | High |
| E-01 | delayed onset | 2 | Partially Supported | Minor | Medium |
| E-02 | depth from round trip | 2 | Supported | none | Medium |
| E-03 | buried defects revealed | 2 | Partially Supported | Major | Medium |
| E-04 | depression with intact surface | 1 | Supported | none | Medium |
| E-05 | 20 GHz standing mode | 2 | Supported | none | Medium |
| E-06 | buried exfoliation step | 2 | Unsupported | Minor | Medium |
| F-01 | outstanding challenge before this work | 2 | Cannot Evaluate | Minor | Low |
| F-02 | technique established | 1 | Supported | none | High |
| F-03 | sonar-like localization | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Laulhé et al., Phys. Rev. Lett. 118, 247401 (2017) | full_text | confirmed |
| C-002 | Bastos et al., Phys. Rev. Materials 3, 044002 (2019) | full_text | confirmed |
| C-003 | Schramm et al., Ultramicroscopy 115, 88 (2012) | metadata | unverified |
| C-004 | Krenner et al., J. Phys. D 59, 093001 (2026) | metadata | unverified |
| C-005 | Tromp et al., Ultramicroscopy 110, 852 (2010) | metadata | unverified |
| C-006 | Bauer, Surface Microscopy with Low Energy Electrons (2014) | metadata | unverified |
| C-007 | Chase et al., Appl. Phys. Lett. 108, 041909 (2016) | metadata | unverified |
| C-008 | Kurtz et al., Nature Materials 23, 890 (2024) | metadata | unverified |
| C-009 | Wan et al., Ultramicroscopy 174, 89 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [10], [30], [31], [34], [37], [38] and [46] were not read; statements resting on them (A-01 on [46], A-02 on [31], A-06 on [30], B-01 on [37, 38], F-01 on [10], the image model on [34]) are unverified. The arXiv search for earlier pump-probe LEEM was exact-phrase only, so novelty is not assessed.
- The mode calculation (2D, semi-analytic finite element, C14 neglected, Si truncated at 2 µm and clamped) is a review check, not a replacement for the paper's simulations.
- Velocities re-measured from compressed videos are approximate. Values read from figures carry the stated reading errors.
- The raw data and COMSOL files are not available.
