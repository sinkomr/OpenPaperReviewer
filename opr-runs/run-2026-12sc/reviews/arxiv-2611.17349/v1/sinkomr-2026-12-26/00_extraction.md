# Phase 0: Extraction

## 1. Bibliographic header
- Title: High-Transmission Cryogenic Fiber-Optic U-Bench Filter for Ultra-Low-Background Single-Photon Detection in Superconducting Devices
- Authors: Elmeri O. Rivasto, Katharina-Sophie Isleif, Friederike Januschek, Axel Lindner, Manuel Meyer, Joakim R. Rosenkilde, José Alejandro Rubiera Gimeno
- Venue: arXiv preprint (physics.ins-det), arXiv:2611.17349v1, submitted 5 Oct 2026. Publicly available.
- Landing page https://arxiv.org/abs/2611.17349v1: no withdrawal, correction or journal reference shown; no ancillary files.

## 2. Abstract (verbatim; the arXiv listing matches apart from markup)
"We report on our progress in implementing a cryogenic fiber-optic U-bench hosting an ultra-narrow bandpass filter, designed to mitigate the dominant fiber-coupled 300 K black-body background observed for superconducting single-photon detectors. While U-benches can be routinely aligned at room temperature to achieve minor optical losses, cooling them down results in substantial misalignment due to thermal contraction of their components. To mitigate the resulting losses, we have integrated cryo-compatible piezo stepper motors to the U-bench, enabling its in situ realignment while cold. In particular, this allows us to shift the temperature dependent transmission window of the used filter by rotating it with respect to the beam axis. First results show that our U-bench filter reaches a transmission coefficient of 38% (4.2 dB loss) at 40 K temperature. We project that the U-bench filter can reduce the black-body background down to 10−8 Hz and 10−3 Hz ranges for 1064 nm and 1550 nm wavelengths, respectively. With the expected background rates and the herein reported transmission coefficient, applying the U-bench filter in series with a transition edge sensor shows great potential in increasing the sensitivity of dedicated rare-event searches. We project that the noise-equivalent power for 1550 nm wavelength could be reduced down to 10−20 W Hz−1/2 range if intrinsic background sources can be sufficiently mitigated."

## 3. Figures, tables, equations
- Eq. (1), p.1: 300 K photon rate integrated over λ0 ± nΔλ; n = 3; Δλ = 137 nm (ΔE = 0.15 eV FWHM) [14], p.1. A = πR², R ≈ 3 µm; Ω = 2π(1−cos θ), NA = 0.14. Text: "one obtains ṅb ∼ 10−4 Hz for λ0 = 1064 nm".
- Fig. 1, p.2: ṅb against total window width 0–400 nm. At 400 nm: 1064 nm curve ≈ 5×10⁻⁴ Hz, 1550 nm ≈ 10 Hz (read, factor ~1.5). At smallest width ≈ 4×10⁻⁹ and 1×10⁻³ Hz. Text p.2: Δλ = 0.5 nm gives ∼10⁻⁸ and ∼10⁻³ Hz.
- Eq. (2), p.2: NEP = (hc/λ)·√(2ṅb)/η.
- Fig. 2, p.2: NEP map at 1550 nm with literature points (ṅb in Hz, η), read ±0.05 decade and ±0.01: Shibata 2013 (0.1, 0.06), Shibata 2014 (0.01, 0.045), Shibata 2015 (10⁻³, 0.02) and (10⁻⁴, 0.013), Yang 2014 (0.40, 0.56).
- Fig. 3, p.3: (a) CAD view of the bench; (b) planned integration with the TES (not yet done).
- Fig. 4, p.4: transmitted power relative to the initial room-temperature value and 40 K flange temperature against time, 0–14 h. Crosses (active alignment): ≈0.41 at 3.5–4.6 h, ≈0.80 at 5.4 h, ≈0.75 at 10 h, ≈0.48 at 13 h, ≈0.75 at 13.4–14 h (±0.02). Temperature ≈55 K at 10 h, ≈42 K at 13–14 h (±3 K). Dots (no alignment): zero by ≈0.65 h. Caption: initial absolute values "in the range of T ≈ 55–70%"; "T ≈ 38%" at end at 40 K.
- Text p.3: initial alignments 1.55–2.6 dB (55–70 %); p.3 end: 4.2 dB (38 %) "approximately 75% of the maximum transmission observed at room temperature".
- Conclusions p.4: filter Δλ ≈ 2 nm at 1064 nm "projects to ṅb ∼ 10−8 Hz"; intrinsic ∼10⁻⁶ Hz [7]; 1550 nm NEP ≈ 10⁻²⁰.

## 4. Methods
- Device (p.2–3): HI1060 fiber (MFD 6.2 µm) on JPE CTTPS1 stage with three CLA2201 piezo steppers (piston, tip, tilt); 60FC-4-A8-07 asphere, f = 8 mm; lens xy on Thorlabs POLARIS-05XY, manual only; Alluxa 1065-1.8 OD6 filter, centre 1065 nm, FWHM < 2 nm, on JPE CSR1 rotator; symmetric receiving side; Al/Invar base plate on the 40 K plate of a Bluefors SD dilution refrigerator; output to a vacuum fiber feedthrough (no TES).
- Readout: PM16-144 for monitoring; handheld PM20 for "actual optical losses".
- Procedure: ex situ alignment in air; pump to 1 mbar; realign; cool at ∼1.5 K/min with manual active alignment; one passive cooldown for comparison. Fig. 4 data sampled at 10 s and averaged.
- Samples: one bench. Fig. 4 shows one active and one passive cooldown; the text says observations were repeated over several cooldowns.
- Unstated: light source (model, linewidth, exact wavelength, power stability); reference point of the transmission (what is divided by what); power-meter calibration; uncertainty on any transmission; number of cooldowns and their end values; filter incidence angle warm and cold; averaging window of Fig. 4; where the temperature sensor is relative to the bench.

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. Piezo motors enable in situ realignment while cold (abstract) — tier 1.
2. Rotating the filter shifts the transmission window (abstract) — tier 1.
3. Transmission 38 % (4.2 dB) at 40 K (abstract, conclusions) — tier 2.
4. Background down to 10⁻⁸ Hz range at 1064 nm (abstract, conclusions) — tier 2.
5. Background down to 10⁻³ Hz range at 1550 nm (abstract) — tier 2.
6. NEP at 1550 nm down to 10⁻²⁰ W Hz^-1/2 range (abstract, conclusions) — tier 2.
7. Great potential for rare-event searches (abstract, conclusions) — tier 2.
8. "High-Transmission" filter (title) — tier 2.

## 8. Open questions
- Q-1 (p.3): How can 38 % be 75 % of a room-temperature maximum if initial values were 55–70 %?
- Q-2 (p.1): Does Eq. (1) with n = 3 and Δλ = 137 nm give 10⁻⁴ Hz?
- Q-3 (p.2, 4): Which 1550 nm filter do the 1550 nm projections refer to?
- Q-4 (p.2, 4): Do the literature efficiencies in Fig. 2 and this filter's transmission measure the same thing?
- Q-5 (p.3): What shows that pulse-tube vibrations have no effect?
- Q-6 (p.3): Does the pressure-change estimate support a focal-point shift as the cause of the pump-down loss?
- Q-7 (p.4, Fig. 4): Is transmission stable below 80 K, given the fall between 10 and 13 h?
- Q-8 (p.4): Which lenses' "four degrees of freedom" are meant (two lenses × x, y)? Consistent with p.2.
