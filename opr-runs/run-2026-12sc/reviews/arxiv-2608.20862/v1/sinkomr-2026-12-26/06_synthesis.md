# Review of "Time-Resolved Thermal Susceptibility Mapping via Low-Temperature Scanning Laser Microscopy"

| | |
|---|---|
| Paper | arXiv:2608.20862v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a chopped-laser scanning microscope and rebuilds the periodic response of each pixel from several hundred lock-in harmonics, shown on a mirror and on a superconducting YBCO resonator. The instrument, the reconstruction and the time-resolved maps are supported by the data. The quantitative thermal analysis is not: the diffusivity of 41.7 mm²/s comes from treating the delay of the response maximum as the phase delay of the fundamental. With the paper's own thermal-wave formula and that diffusivity, the maximum within 100 µm should lag the laser switching by about 0.01 ms or less, not the 0.3 ms measured (I-1). The explanation of the two-step average response is supported qualitatively but not quantified (D-15, minor).

**In plain language.** The microscope heats one spot at a time with a blinking laser and records how a superconducting circuit reacts, then assembles a slow-motion film of one blink cycle. That film-making method works. The number the paper extracts for how fast heat spreads rests on a mismatch between what was measured and what the formula describes, so it should not be used.

## 2. What the paper establishes

- A modular laser scanning microscope with shown scale and spot-size calibration (A-01, A-02, A-03, A-07).
- Inverse-FFT reconstruction of periodic responses from lock-in harmonics, checked against an oscilloscope on a chopped beam (C-01, C-10, C-11, F-01).
- Time-resolved susceptibility maps of the resonator with frames far finer than the scan time (D-05, D-06, D-07, F-02, F-03, F-06).
- Response waveforms that distort and lag progressively away from the current-carrying strip (E-02, E-03, E-07, F-04), consistent with heat having to reach the strip.
- A threshold-thermometry estimate of the temperature profile around the laser spot, qualitatively (B-05).
- The paper states itself that the maps are not spatiotemporal thermographs and that the "sensitive region" idea is loose.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The diffusivity and the claim that the method yields thermal parameters (E-05, E-06, F-05)

The Discussion fits delay against distance (Fig. 6d, orange; about 0.31 ms at 100 µm) and sets the slope to v = √(2Dω), the phase speed of the sinusoidal fundamental, arguing that higher harmonics are damped. With D = 41.7 mm²/s and 180 Hz the thermal length is λ = √(2D/ω) = 272 µm, so all fitted points have r < 0.4 λ. The paper's Annex says that in this regime the response follows the square drive. Summing its Eq. 8 gives a maximum 0.006 ms after switch-off at 100 µm (0.01 ms for a line-shaped sensitive region), while the fundamental alone would lag 0.33 ms. The same D also predicts waveforms that have completed 55 to 77% of their swing 0.5 ms after switch-on at 100 µm, where the curves measured deep in the ground plane (Fig. 6b) have completed about 10%. The quoted ±1.2 mm²/s is only the fit error. Interfaces, geometry or a much smaller D could cause the lag; a smaller D alone would not make the delay linear, so no corrected value is offered. Resolution: a forward fit of the waveforms, or a first-harmonic phase analysis, validated on a substrate of known diffusivity.

## 4. Minor and cosmetic points

- 100x spot size shows no growth toward the edges in Fig. 2c (A-04, Contradicted).
- Distortion figures are given without data; 6 µm is not negligible as a position error at high magnification (A-05, A-06).
- Thermometry: 1/r holds only to about 20 µm; the 8.4 K curve is flat; 50 K has no calibration; linearity in power is untested (B-01 to B-04).
- Eq. 5 needs its transform convention; Hermitian extension does not add resolution; the oscilloscope remark is unsupported (C-02, C-03, C-05).
- Three lock-ins cannot by themselves record 300 harmonics at once (assuming one frequency per SR830, not checked in its manual); time constant, dwell and total scan time are missing (C-06).
- Sample spacing on the resonator is 9.3 µs, not "a few µs" in effect, and the chopper edge is about 20 µs wide (C-12).
- Traces are offset and normalized although the text says they are centred on zero (C-08).
- Linearity of the detector signal in the frequency shift is not shown (D-04).
- The two-step average response is explained qualitatively: off-strip pixels supply most of the slow part, but the split is not computed, no simulated average trace is compared with Fig. 5a, and the model parameters were tuned (D-15).
- a²/D is at most about 1 µs with the paper's values, against an observed rise near 0.1 ms (D-08).
- Meander "saturation", the phase-delay cause and the model agreement are stated more firmly than shown (D-09, D-12, D-13, D-14).
- Delay slope quoted with fit error only (E-04). Eq. 6 is a factor 2 low for a surface source (E-08).
- Sample doping: "optimally doped" here, "oxygen-deficient" in the title of Ref. [33] (D-01). The factor 1+2g/w could not be checked (D-10).
- Outlook statements go beyond one device at one frequency (F-07, F-08).
- The two S21 curves of Fig. 5b are described as 30 K and 32 K in the text and as laser away and near in the caption.

## 6. References

[28] supports its use (read as preprint). [36] supports its use (abstract). [33], [34] and [35] could not be read well enough to judge the specific statements. No reference was found to contradict its use.

## 7. Methods

Scale calibration and the mirror test are sound. Gaps: acquisition protocol and transform details, thermometer calibration and power dependence, the delay analysis, a model compared only by eye with tuned parameters, and no data or code statement.

## 8. What would settle the open questions

1. (Resolves I-1.) Forward-model fit or first-harmonic phase against distance, with a reference substrate.
2. (Sharpens D-15.) Decomposition of the average trace and a simulated δ̄(t) with independently measured κ and Cv.
3. Repeat at a second chopping frequency.
4. Publish scan protocol, processing code and harmonic maps; give Tc and R(T) of the resonator.
5. R(T) of the Nb junction to 100 K and a power sweep.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: calibrated custom microscope | established |
| C-01: multiharmonic inverse-FFT reconstruction | established |
| D-05: images faster than the scan | established |
| F-02: standing wave imaged in time | established |
| F-03: sensitivity follows current density | established |
| F-04: contrast evolution reflects diffusion | established |
| F-05: thermal parameters can be estimated | established in part |
| F-06: susceptible regions revealed | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Instrument built and calibrated | 1 | Supported | none | High |
| A-02 | Little spot distortion below 50x | 1 | Supported | none | High |
| A-03 | 50x spot grows toward the boundary | 1 | Supported | none | Medium |
| A-04 | 100x spot grows toward the boundary | 1 | Contradicted | Minor | High |
| A-05 | Distortion amplitude | 1 | Unsupported | Minor | High |
| A-06 | Distortion is negligible | 1 | Partially Supported | Minor | Medium |
| A-07 | Simultaneous optical and electrical images | 1 | Supported | none | Medium |
| B-01 | Temperature profile approaches 1/r | 1 | Partially Supported | Minor | Medium |
| B-02 | Profile assembled from several base temperatures | 1 | Partially Supported | Minor | Medium |
| B-03 | Peak temperature rise of about 50 K | 2 | Unsupported | Minor | High |
| B-04 | Linear in laser power | 2 | Unsupported | Minor | Medium |
| B-05 | Intense near heating, weak far tail | 1 | Supported | none | High |
| C-01 | Multiharmonic reconstruction | 2 | Supported | none | High |
| C-02 | Coefficient definition | 1 | Partially Supported | Minor | High |
| C-03 | Hermiticity doubles resolution | 1 | Partially Supported | Minor | High |
| C-04 | Minimum time step | 1 | Supported | none | High |
| C-05 | Oscilloscope would be much poorer | 1 | Unsupported | Minor | Medium |
| C-06 | Simultaneous recording of 300 harmonics | 1 | Partially Supported | Minor | Medium |
| C-07 | Speed-up from parallel lock-ins | 1 | Supported | none | Medium |
| C-08 | Traces centred on zero | 1 | Partially Supported | Minor | High |
| C-09 | DC term only shifts the trace | 1 | Supported | none | High |
| C-10 | Square-wave spectrum | 1 | Supported | none | High |
| C-11 | Fidelity of the mirror reconstruction | 1 | Supported | none | High |
| C-12 | Few-µs resolution on the resonator | 2 | Partially Supported | Minor | High |
| C-13 | Cited AFM precedent | 1 | Supported | none | Medium |
| D-01 | Sample is optimally doped YBCO | 1 | Cannot Evaluate | Minor | Low |
| D-02 | Two-step average response | 1 | Supported | none | High |
| D-03 | Sign of the signal | 1 | Supported | none | High |
| D-04 | Signal proportional to frequency shift | 2 | Unsupported | Minor | Medium |
| D-05 | Images faster than the scan | 2 | Supported | none | Medium |
| D-06 | Early response on the meander | 1 | Supported | none | High |
| D-07 | Central conductor fastest | 1 | Supported | none | High |
| D-08 | Fast time scales as a²/D | 2 | Unsupported | Minor | High |
| D-09 | Meander saturates by 185 µs | 1 | Partially Supported | Minor | Medium |
| D-10 | Edge current factor | 1 | Cannot Evaluate | Minor | Low |
| D-11 | Ground-plane heat arrives late | 2 | Supported | none | Medium |
| D-12 | Phase delay from finite diffusivity | 2 | Partially Supported | Minor | Medium |
| D-13 | Model reproduces the experiment | 2 | Partially Supported | Minor | Medium |
| D-14 | Parameters matched to the data | 2 | Partially Supported | Minor | Medium |
| D-15 | Origin of the two-step behaviour | 2 | Partially Supported | Minor | Medium |
| E-01 | Harmonics damp and travel differently | 1 | Supported | none | High |
| E-02 | Waveform distorts with distance | 1 | Supported | none | High |
| E-03 | Delay of a few percent of the period | 1 | Supported | none | High |
| E-04 | Heat propagation speed | 2 | Partially Supported | Minor | Medium |
| E-05 | Delay equals fundamental phase delay | 2 | Contradicted | Major | High |
| E-06 | Diffusivity value | 2 | Unsupported | Major | High |
| E-07 | Saturating delay inside the meander | 2 | Supported | none | Medium |
| E-08 | Point-source temperature at the surface | 1 | Partially Supported | Minor | High |
| E-09 | Separating κ and D | 2 | Supported | none | Medium |
| F-01 | Validation on a square wave | 1 | Supported | none | High |
| F-02 | Imaging a standing wave in time | 2 | Supported | none | Medium |
| F-03 | Current density sets sensitivity | 1 | Supported | none | High |
| F-04 | Contrast evolution reflects diffusion | 2 | Supported | none | Medium |
| F-05 | Thermal parameters can be estimated | 2 | Partially Supported | Major | Medium |
| F-06 | Reveals susceptible regions | 1 | Supported | none | High |
| F-07 | Opportunities in other systems | 1 | Partially Supported | Minor | Medium |
| F-08 | Broadly applicable tool | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Borgani et al. 2019 | full_text | confirmed |
| C-002 | Lejeune et al. 2026 | abstract | confirmed |
| C-003 | Culbertson et al. 1998 | abstract | confirmed |
| C-004 | Salazar 2006 | abstract | corrected |
| C-005 | Shirane and Ito 2012 | abstract | confirmed |
| C-006 | Langenberg et al. 2016 | abstract | unverified |
| C-007 | Zhuravel et al. 2006 | full_text | confirmed |

The benchmark sources printed on the core checklist cards were not opened; no finding rests on them.

## Appendix C: Limits of this review

- The Supplementary animation is not on arXiv and was not seen.
- The SR830 manual, the textbook [32], and the full texts of [33], [34], [35] could not be read; several hosts were refused by the session's network.
- No raw data or code. Plot values were read from 300 dpi renderings.
- The forward calculation behind I-1 idealizes geometry and interfaces (Methods, Topic 4).
