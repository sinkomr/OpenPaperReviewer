# 00 Extraction

## 1. Header
- Title: Solid-state nuclear magnetic resonance search for axion-like dark matter with broadband SQUID magnetometry
- Authors (as printed): Andrew J. Winter, János Ádám, Deniz Aybas, Dmitry Budker, Derek F. Jackson Kimball, Surjeet Rajendran, Arne Wickenbrock, Alexander O. Sushkov
- arXiv:2609.07908v1 [hep-ex], 7 Sep 2026; 14 pages; public.
- Notices: none on the arXiv abstract page; no ancillary files. The page lists a journal reference, Universe 12, 327 (2026), doi:10.3390/universe12110327. Crossref shows no update or retraction record for it.
- v1 is the version reviewed. Only the published version's Crossref abstract was read (after the v1 numbers had been checked). It gives mass ranges 18.9–20.6 and 21.6–21.9 neV and bands 4.57–4.97 and 5.23–5.29 MHz, and keeps |g_d| < 4×10^-4 GeV^-2.

## 2. Abstract (verbatim)
"We report the results of an experimental search for ultralight axion-like dark matter in the mass ranges 19.5–20.5 and 21.5–22 neV. The Cosmic Axion Spin Precession Experiment-electric probes the axion-nuclear electric dipole moment coupling. We perform solid-state nuclear magnetic resonance on 207Pb spin ensembles which reside in a polarized ferroelectric crystal. The background axion-like dark matter field induces an oscillating torque on the 207Pb spins via the electric dipole moment coupling gd. The experiment is calibrated with pulsed magnetic resonance measurements covering two frequency bands (4.6–5.0 and 5.2–5.3 MHz) that correspond to the axion Compton frequencies associated with the identified axion mass ranges. By sweeping the leading magnetic field applied to the sample, we are able to detect the 207Pb nuclear magnetic resonance in these frequency ranges using a superconducting quantum interference device, inductively coupled to the sample with a broadband circuit. We establish the upper bounds |gd| < 4×10^-4 GeV^-2 with 95 % confidence in these frequency bands. Our results demonstrate the detection and small-tip angle calibration of low-field 207Pb nuclear magnetic resonance, allowing for sensitivity to axion-like dark matter in the nanoelectron-volt axion mass range."

The arXiv listing abstract matches.

## 3. Figures, tables, equations
- Eq. (1), p.2: Mxy = λ(ω0−ωa) Mz Ωa.
- Eq. (2), p.4: Curie law, µ0Mz ∝ n γ² ħ² I(I+1) Bz/(3 kB T).
- Eq. (3), (4), p.4-5: VN(t) = AN e^(−t/T2*) cos(ω0t+φ); AN = A0 cos^N θ.
- Fig. 1, p.3: probe and circuit; Lp 1 µH, Le 10 µH, Lin 1.8 µH, Min 8.5 nH.
- Fig. 2, p.4: pulse-sequence cartoon.
- Fig. 3a, p.6: FID spectrum at 4697 kHz, 20 averages; stated FWHM 9 kHz; real-part half-maximum width about 10–11 kHz read from the plot.
- Fig. 3b, p.6: FID amplitude vs pulse length: (10 µs, 0.115±0.038 mV), (20 µs, 0.293±0.012), (40 µs, 0.707±0.034); read ±0.005 mV.
- Fig. 3c, p.6: amplitude vs pulse number; A0 ≈ 0.44 mV; fitted curve levels off near 0.04 mV.
- Fig. 3d, p.6: 12 points of A0 vs θ, θ = 0.079–0.175 rad; fit α = 3.6±0.1 mV/rad. Point at θ ≈ 0.149 has A0 ≈ 0.41±0.015 mV (line: 0.54).
- Fig. 4, p.7: "excitation spectrum λ(ω)" vs carrier frequency at Larmor 4639 kHz, 40 µs pulses; peak ≈ 18.4 (axis "1/kHz"); points at ±10 kHz ≈ 13.7–13.9.
- Fig. 5, p.8: histogram of optimally filtered PSD at 4757 kHz; σ ≈ 0.0226 µV²; threshold ≈ 0.075 µV².
- Fig. 6, p.9: injected vs extracted g_d; unfiltered points at 5e-3 to 1e-1, Savitzky-Golay points at 1.5e-3 to 5e-3; ≈9 % suppression.
- Fig. 7, p.10: excluded region. Covered 4.568–4.767, 4.788–4.970, 5.232–5.292 MHz (±0.003). Minima ≈ 3.8–4.6e-4 (bands 1, 2), ≈ 5.0–5.5e-4 (band 3); cusps ≈ 4.7–7.4e-4 GeV^-2 (read ±0.2e-4). 22 scallops.

## 4. Methods as stated
- Sample: one PMN-PT cylinder, diameter 4.5 mm, length 5 mm (p.2); Pr = (22±2) µC/cm², E* = 340 kV/cm, theory uncertainty ≈50 % (p.2). Sample list appears only here.
- Pickup: second-order NbTi gradiometer 5/10/5 turns, radius 2.3 mm; single-stage Magnicon C6XXL SQUID; Helmholtz excitation 17 turns, radius 7 mm (p.2).
- Calibration: pulsed NMR, 40 µs pulses, FID averaged in bins of 20, Lorentzian fits; Bz 0.5–0.6 T, stated as 4.6–5.2 MHz (p.4).
- T1 = (17±2) s at 4.6 MHz by saturation recovery (p.6).
- Search: 12–13 May 2022; 22 field points; step 2Γ/π ≈ 20 kHz; at each, calibration, 5 min scan, 5 min rescan; blocks ≈30 s; "68 blocks" per field (p.7).
- Analysis: PSD per block, average W blocks; two-step Savitzky-Golay filtering; matched filter with halo lineshape; threshold 3.355σ; 8484 candidates; 8226 rejected by field dependence, 258 by rescan; injection test; ≈9 % attenuation correction (p.7–9).
- Unstated: liquid-He temperature value; W; SG window and order; bin width; formula converting filtered PSD to g_d; which λ and normalization enter the limit; how spectra from scan, rescan and neighbouring fields are combined; veto criteria; repetition interval of calibration pulses; ρDM's effect on limit.

## 5. Supplementary material
None supplied, none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims (tier)
1. Search in mass ranges 19.5–20.5 and 21.5–22 neV (Abstract) — 2.
2. Calibration covers 4.6–5.0 and 5.2–5.3 MHz (Abstract) — 2.
3. 207Pb NMR detected with a broadband SQUID circuit (Abstract) — 2.
4. |g_d| < 4×10^-4 GeV^-2 at 95 % in these bands (Abstract, Sec. IV) — 2.
5. Detection and small-tip-angle calibration demonstrated (Abstract) — 2.
6. No discovery (Sec. IV) — 2.

## 8. Open questions
- Q-1: Do 19.5–20.5 neV correspond to 4.6–5.0 MHz? (p.1, 9)
- Q-2: Does Fig. 7 cover the full stated bands, and lie below 4e-4 across them? (p.10)
- Q-3: Is Fig. 4 the spin lineshape or the 40 µs pulse's excitation bandwidth? (p.7)
- Q-4: Why is λ's axis in 1/kHz when the area is unity? (p.7)
- Q-5: Is Fig. 3b proportional within its errors? (p.6)
- Q-6: Why 12 points in Fig. 3d for 22 fields, and why does θ vary by 2.2×? (p.5-6)
- Q-7: How is 68×30 s consistent with 5+5 min? (p.7)
- Q-8: Was the limit converted from 3.335σ (or 3.355σ) rather than 5σ? (p.9)
- Q-9: Was injection tested near g_d = 4e-4? (p.9)
- Q-10: Does Eq. (1) have the right prefactor for a unit-area λ? (p.2)
- Q-11: Does ref. [31] give 3.6e-42 GeV^4? (p.1)
- Q-12: Can the limit be reproduced from α, λ and Fig. 5's noise? (p.6-10)
No text addressed to a reviewer or AI was found.
