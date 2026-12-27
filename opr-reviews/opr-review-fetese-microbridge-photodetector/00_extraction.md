# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Sub-nanosecond reset time and timing jitter in superconducting Fe(Te,Se) microbridge photodetectors above 10 K
- **Authors (as printed):** Aswini K. Pattanayak (1,2), Jagi Rout (1), Ethan G. Arnault (1,2), Sathwik Bharadwaj (3), Pankaj K. Jha (1,2)
- **Affiliations (as printed):** (1) Department of Electrical Engineering and Computer Science, Syracuse University, Syracuse, New York 13244, USA; (2) Institute for Quantum & Information Sciences, Syracuse University; (3) Department of Physics, Worcester Polytechnic Institute, Worcester, Massachusetts 01609, USA
- **Venue:** arXiv preprint, category cond-mat.supr-con
- **Identifier:** arXiv:2612.07899 (doi:10.48550/arXiv.2612.07899)
- **Version reviewed:** v1, submitted 4 Dec 2026 (the only version listed on the abstract page on 2026-12-12). 20 pages, 4 figures.
- **Publicly available:** yes.
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2612.07899v1, opened 2026-12-12) shows no withdrawal, correction or other notice. No ancillary files are attached (https://arxiv.org/src/2612.07899v1/anc returns "No Ancillary files for 2612.07899v1").
- **Declared competing interest (as printed, Notes):** three authors are named inventors on a provisional patent application covering part of the work. Recorded as a bibliographic fact only.
- **Declared AI use (as printed, Acknowledgments):** Claude and ChatGPT were used for data processing/plotting workflows, editing, and to "identify some literature references". Recorded as a fact; no text in the paper is addressed to a reviewer or an AI system.

## 2. Abstract (verbatim)

"Superconducting nanowire single-photon detectors (SNSPDs) offer near-unity system detection efficiency, nanosecond reset times, picosecond timing jitter, and ultralow dark-count rates, but their few-kelvin operation demands cryogenics that dominate system size, weight, and power. Higher-transition-temperature superconductors could relax this requirement. Here, we demonstrate fast photodetection above liquid-helium temperature in an exfoliated, hexagonal boron nitride (hBN)-encapsulated microbridge of the iron-based superconductor Fe(Te,Se). Under pulsed 531 nm illumination, the device self-resets without latching across the tested bias range, with average reset times of 206 ps at 3.7 K and 268 ps at 10.1 K. The minimum timing jitter, 115 ps at 3.7 K, rises to 370 ps at 10.1 K, qualitatively consistent with a photo-induced electrothermal-instability model. Power-dependent switching statistics show that, in its present geometry, the device is an energy-threshold switch rather than a single-photon detector. These results identify iron-based superconductors as candidates for fast photodetectors with simpler, lower-power cryocoolers."

## 3. Structure

The paper is a letter-style article with no numbered sections. Page numbers are those printed (pdf pages 1–20).

| Location | Content |
|---|---|
| p. 1 | Title, authors, abstract, keywords |
| p. 2–3 (paras 1–2) | Motivation: cryogenic burden of SNSPDs; cuprate and MgB2 detectors; iron-based superconductors; prior Fe-based detector work (refs 35–38); open question |
| p. 3 (para 3) | Summary of the work and results |
| p. 3–4 | Material choice, fabrication (exfoliation, hBN capping, CPW electrodes), readout circuit |
| p. 4 | Electrical characterization: I–V, R(T), Tc, RN, Rc, sheet resistance, Ic(T) fit (Fig. 1) |
| p. 4–5 | Gap estimate (BCS ratio), photon energy, hotspot vs. many-photon switching, readout mechanism |
| p. 5 | Photoresponse and reset time τ30; L/R estimate with contacts; kinetic-inductance estimate; temperature dependence (Fig. 2) |
| p. 5–7 | Timing jitter: measurement, contributions, bias/temperature dependence (Fig. 3); electrothermal-instability model, eqs 1–3; fit |
| p. 7–8 | Power-dependent switching, amplitude vs power, energy-threshold interpretation, switching rate vs bias (Fig. 4) |
| p. 8 | Comparison with other detectors (reset time, jitter, kinetic inductance per square) |
| p. 8–9 | Latch-free operation and current-diversion argument |
| p. 9 | Device 2 (summary only; details in SI); limitations |
| p. 9–10 | Route to single-photon detection (geometry scaling), thickness and edge-quality caveats |
| p. 10 | Summary paragraph |
| p. 10–11 | Associated content (SI list), author information, competing interests, acknowledgments, data availability |
| p. 12–16 | References 1–67 |
| p. 17–20 | Figures 1–4 with captions |

## 4. Figures, tables and numbered equations

- **Fig. 1a** – crystal-structure cartoon. Background.
- **Fig. 1b** – optical micrograph of device (Au electrodes, Fe(Te,Se) flake, hBN). Supports device geometry; no scale bar visible in the rendered figure.
- **Fig. 1c** – readout schematic (SMU 2450, 10 kΩ series resistor, bias tee, amplifier, oscilloscope/counter) and CPW inset (8 µm gap, 150 µm signal line, 200 µm gap). Supports method claims.
- **Fig. 1d** – two-probe I–V curves, 3.7–10.1 K. Supports Ic, hysteresis, switching. The low-voltage branch is curved and reaches Ic at roughly 15–20 mV at 3.7 K (read from the plot).
- **Fig. 1e** – R(T) with logistic fit, Tc = 13.1 ± 0.1 K; residual ≈ 400 Ω below ≈ 10 K. Supports Tc, RN, Rc.
- **Fig. 1f** – Ic(T) with empirical fit (Ic(0) = 27.2 µA, Tc = 13.3 K, p = 0.97). Supports Ic(T).
- **Fig. 2a,b** – single-shot oscilloscope photoresponse traces at 3.7 and 10.1 K, 150 nW, 0.9 Ic; peak ≈ 3.5 and ≈ 3.1 mV; ringing at ≈ 2.2 GHz visible before and after the pulse at ≈ 0.5–1 mV; representative τ30 194 ps and 245 ps. Supports reset-time headline.
- **Fig. 2c** – mean τ30 vs T (3.7–10.1 K) with SEM error bars; ≈ 205–218 ps up to 8 K, 244 ps at 9 K, 267 ps at 10.1 K. Supports reset-time values and T dependence.
- **Fig. 3a** – measured arrival-time histograms at 0.9 Ic, 3.7–10.1 K (10 ps bins). Supports jitter and delay shift.
- **Fig. 3b** – model arrival-time distributions from eqs 1–3. Supports model comparison.
- **Fig. 3c** – jitter FWHM vs Ib/Ic for 7 temperatures, with model curves. Supports 115 ps minimum, 370–470 ps at 10.1 K, and model fit.
- **Fig. 4a,b** – 100 µs oscilloscope records at 10.1 K, 50 and 170 nW (two-stage amplifier chain). Supports switching-probability statements.
- **Fig. 4c** – mean pulse amplitude vs incident power at 10.1 K with saturating-exponential fit; noise floor ≈ 14.5 mV. Supports energy-threshold interpretation.
- **Fig. 4d** – switching rate vs Ib at 10.1 K, 50 nW. Supports bias dependence and ≈0.48 switching probability.
- **Eq. 1** – switching delay ts = (1/λ) ln(δTcrit/δT0).
- **Eq. 2** – jitter J = 2√(2 ln 2) σ_lnδT0 / λ(T, Ib).
- **Eq. 3** – empirical jitter model J(T, Ib) = J0 √(1 + r²(1 − Ib/Ic(T))²) / (1 − T/Tc); fit J0 ≈ 72 ps, r ≈ 3.5.
- In-text formulas: τ30 = ln(10/3) Leff/(Rc + Rload); Lk□ = ħR□/(π∆); current-diversion fraction Rs/(Rs + Rc + Rload); Ic(T) = Ic(0)[1 − (T/Tc)²]^p.
- **Tables S1, S2** (SI, not supplied): device comparison; comparison with other detectors.

## 5. Methods summary

- **Material:** flakes exfoliated from a bulk FeTe0.6Se0.4 crystal (source of crystal not stated in main text); transferred onto pre-patterned Au CPW electrodes in an N2 glovebox, capped in situ with hBN. Fabrication details deferred to SI S1.
- **Device 1:** straight microbridge, w ≈ 0.9–1.0 µm, l = 8 µm (electrode gap), thickness 36 nm from AFM (SI S2, not supplied). How the width was defined (natural flake edge or patterned) is not stated in the main text.
- **Device 2:** second, independently fabricated bridge, Tc ≈ 13.8 K; all data in SI S6, S7, Table S1 (not supplied).
- **Transport:** two-probe I–V with Keithley-type SMU (labelled "SMU 2450") through a 10 kΩ series resistor; dual sweeps; R(T) with logistic fit; Ic(T) fit with an empirical exponent. Four-probe measurement on a separate flake (SI S3, not supplied). Excitation current for R(T) not stated.
- **Optical:** 531 nm laser, 68 ps pulses, 2.5 MHz repetition, average powers 50–170 nW; 150 nW ≈ 1.6 × 10^5 photons per pulse incident on the cryostat. Spot size, focusing, absorption fraction, and how "absorbed" photon numbers were derived are deferred to SI S1 (not supplied). Absorbed numbers quoted: ≈1.1 × 10^4 photons (≈4.3 fJ) per pulse at 50 nW.
- **RF readout:** bias tee, amplifier(s), oscilloscope (Fig. 2: amplifier chain not specified in the main text; Fig. 4: two-stage chain) or time tagger (Fig. 3, 4d: two-stage chain, bandwidth ≈ 1 GHz limited by second amplifier). Amplifier gains, oscilloscope bandwidth and sampling rate are not stated in the main text.
- **Reset time:** τ30 = time for output-pulse amplitude to fall to 30% of peak; averaged over "many pulses" (number not stated); error bars are SEM. Whether averaging is of τ30 values from single shots or of an averaged waveform is not stated precisely.
- **Jitter:** start–stop coincidence relative to laser sync; 10 ps bins; FWHM by linear interpolation of half-maximum crossings; laser+instrument jitter ≈ 54 ps FWHM, not deconvolved. Number of events per histogram not stated.
- **Switching rate:** time tagger with trigger above noise; rate vs bias at 50 nW, 10.1 K.
- **Dark counts:** "no recorded dark counts between 0.6 Ic and 0.95 Ic" (SI S4, not supplied); integration time not stated in main text.
- **Model:** linearized electrothermal instability, eqs 1–3, with an empirical bias factor; 2-parameter fit (J0, r) with Tc fixed at 13.1 K. Fit procedure and goodness of fit not stated in main text (SI S5, not supplied).
- **Statistics:** SEM for τ30; ± uncertainties on fit parameters; no uncertainties on jitter points or on photon numbers.

## 6. Supplementary material

The main text cites a Supporting Information PDF with sections S1–S8 and Tables S1–S2. **None of it was supplied**: it is not part of the arXiv PDF, and the arXiv record lists no ancillary files. Items referred to and not available:

- S1: fabrication, cryostat, device mounting, optical setup, amplifier chain, absorbed photon/energy calculation, instrument jitter (54 ps)
- S2: AFM thickness of Device 1 (36 nm)
- S3: four-probe transport of a separate hBN-encapsulated flake
- S4: dark-count characterization
- S5: derivation of the jitter model (eq 3)
- S6, S7, Table S1: Device 2 transport and photoresponse; device comparison
- S8: kinetic inductance per square comparison
- Table S2: comparison with other superconducting photodetectors (reset times)

Headline claims that depend partly on these: the absorbed-photon threshold (≈10^4 absorbed photons; S1), "no recorded dark counts" (S4), the reproducibility on Device 2 (S6, S7), and the comparison of reset times with low-Tc detectors (Table S2). The run is automated, so the user could not be asked to supply them; claims resting only on them will be Cannot Evaluate.

## 7. Data and code availability

"The data that support the findings of this study, and the code used for data acquisition and model fitting, are available from the corresponding author upon request." No public repository.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H-1 | Fast photodetection above liquid-helium temperature in an exfoliated hBN-encapsulated Fe(Te,Se) microbridge; operates up to at least 10.1 K | Abstract; p. 3; p. 10 summary | 2 |
| H-2 | Device self-resets without latching across the tested bias range, without shunt resistor or series inductor | Abstract; p. 3; p. 8 | 2 |
| H-3 | Average reset times τ30 = 206 ps at 3.7 K and 268 ps at 10.1 K ("sub-nanosecond reset") | Abstract; p. 5; Fig. 2c; title | 2 |
| H-4 | Minimum timing jitter 115 ps at 3.7 K, rising to 370 ps at 10.1 K | Abstract; p. 6; Fig. 3c | 2 |
| H-5 | Jitter bias/temperature dependence qualitatively consistent with a photo-induced electrothermal-instability model | Abstract; p. 6–7; Fig. 3 | 2 |
| H-6 | Power-dependent switching statistics show the device is an energy-threshold switch (≈10^4 or more absorbed photons) rather than a single-photon detector | Abstract; p. 3; p. 7–8; Fig. 4 | 2 |
| H-7 | Reset time shorter than the nanosecond-scale reset times of established low-Tc detectors | p. 8; Table S2 | 2 |
| H-8 | Whether any iron-based superconductor can operate as a fast self-resetting switching photodetector above LHe temperature had remained open (novelty) | p. 3 | 2 |
| H-9 | These results identify iron-based superconductors as candidates for fast photodetectors with simpler, lower-power cryocoolers | Abstract; p. 10 | 2 |

## 9. Open questions

- Q-1. Is the measured τ30 (≈200 ps) a property of the device or of the readout? The paper's own L/R estimate gives 1–9 ps, the time-tagger chain bandwidth is ≈1 GHz, and the oscilloscope-chain bandwidth for Fig. 2 is not stated.
- Q-2. In Fig. 2b the 30% level (≈1 mV) is comparable to the ≈2.2 GHz ringing amplitude (≈0.5–1 mV) seen before the pulse. How much does ringing set the τ30 values?
- Q-3. How many pulses were averaged for τ30, and is the SEM the right uncertainty for a quantity that may be systematically bandwidth-limited?
- Q-4. How was latching excluded at every bias and temperature: by the SMU DC voltage, by the pulse train, or otherwise? Over what time window?
- Q-5. How were "absorbed" photon numbers (≈1.1 × 10^4 at 50 nW, ≈21% of ≈5.4 × 10^4 incident) obtained? Spot size and absorption fraction are in the missing SI S1.
- Q-6. Does the amplitude growth with power (Fig. 4c) discriminate a threshold switch from a low-efficiency single-photon response, given that with Rc + Rload ≈ 450 Ω and Rs between 417 Ω and 3.5 kΩ the paper's own diversion fraction depends on the size of the resistive region? Was the count probability vs mean photon number (log–log slope) measured?
- Q-7. Electrical-noise jitter scales with pulse amplitude and slope, both of which fall with bias current. Can this alone account for the bias and temperature dependence of jitter, without the electrothermal model?
- Q-8. The low-voltage I–V branch at 3.7 K reaches Ic at roughly 15–20 mV (Fig. 1d), i.e. ≈0.6–0.8 kΩ, not the 0.4 kΩ residual resistance from Fig. 1e. Is the contact resistance current-dependent, and does that change the L/R and diversion estimates?
- Q-9. What was the dark-count integration time behind "no recorded dark counts" (SI S4, missing)?
- Q-10. Is Fig. 2's pulse amplitude (≈3.5 vs ≈3.1 mV, at bias currents differing by ≈2×) consistent with a full resistive switch? Amplifier gains are not given.
- Q-11. Jitter points in Fig. 3c have no uncertainties, and the number of counts per histogram is not given.
- Q-12. Device 2 jitter was extracted by a Gaussian fit, not the half-maximum interpolation used for Device 1; are the two comparable?
- Q-13. The model fit (Fig. 3c) underestimates 3.7 K jitter at low bias by ≈30% and is steeper than the 10.1 K data; is the fit quality quantified anywhere?

## 10. Summary

The authors exfoliate a 36-nm-thick flake of the iron-based superconductor Fe(Te,Se), cap it with hBN, and place it across an 8-µm gap in a coplanar-waveguide electrode, forming a ≈1-µm-wide microbridge with Tc ≈ 13 K. Biased just below its critical current and hit with green laser pulses, the bridge produces short voltage pulses that decay within about 0.2–0.27 ns and does not stay stuck in the resistive state, from 3.7 K up to 10.1 K. The arrival time of these pulses scatters by 115 ps at best at 3.7 K and by 370 ps or more at 10.1 K, and a simple electrothermal-instability model reproduces the trends qualitatively. Because roughly ten thousand absorbed photons per pulse are needed for a response, the device is a threshold optical switch, not a single-photon detector. The authors argue that iron-based superconductors are promising for fast detectors needing less cooling.
